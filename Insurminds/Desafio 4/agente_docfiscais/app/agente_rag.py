from dotenv import load_dotenv
from os import getenv
from app.modelos.outputschema import OutputSchema
from time import time
import re
from pathlib import Path

from langchain_core.globals import set_debug, set_llm_cache
from langchain_core.caches import InMemoryCache
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import AIMessage
from langchain_openai import ChatOpenAI

from langfuse import get_client, propagate_attributes
from langfuse.langchain import CallbackHandler


set_debug(True)
#set_verbose(True)

ENV_PATH = (
                Path(__file__) # O CAMINHO DO ARQUIVO ATUAL
                .resolve() # RESOLVE O CAMINHO ABSOLUTO
                .parent # RETORNA O CAMINHO DA PASTA PAI DO ARQUIVO ATUAL
            )
            

load_dotenv(dotenv_path=f"{ENV_PATH}/.env")  # CARREGANDO O ARQUIVO .env DA PASTA DO APP, pois antes só funcionaria se 
                                             # o processo fosse iniciado na pasta correta, ou quando o arquivo .env está no diretório de trabalho atual. 
                                             # No seu projeto, a aplicação é iniciada em um diretório diferente do que contém o arquivo da aplicação, 
                                             # então o Python não encontrava o arquivo app/.env.

client = get_client()

with client.start_as_current_observation( # INICIANDO COM A OBSERVAÇÃO PARA CRIAR O NOSSO TRACE. Tudo aqui dentro aparecerá no Langfuse
        # 1 - CRIAÇÃO DO SPAN ROOT
        as_type="span", # O SPAN ROOT (O primeiro span, o que inicia o trace). REPRESENTA A EXECUÇÃO DO MODELO. O TIPO DO TRACE
        name="agente-docfiscais-batch-llm-as-judge-monitoring" # NOME DO SPAN
) as root_span:

      ANSWER_MODEL = "gpt-5.4-mini"
      ANSWER_PROMPT_NAME = "agente_docfiscais"
      ANSWER_PROMPT_LABEL = "production"

      JUDGE_MODEL = "gpt-6-luna"
      JUDGE_PROMPT_NAME = "agente_docfiscais_judge"
      JUDGE_PROMPT_LABEL = "production"

      CRITICAL_THRESOLD_SCORE = 3

      # ESSES PARÂMETROS SÓ PODEM ESTAR DENTRO DE PROPAGATED ATTRBIUTES
      span_attributes = {
                  "session_id": "monitoring-session-123",
                  "user_id": "id-123",
                  "tags": ["agente_docfiscais", "llm-as-judge-monitoring"],
                  "metadata": {
                        "version": "V1",
                        "answer_model": ANSWER_MODEL,
                        "answer_prompt_name": ANSWER_PROMPT_NAME,
                        "answer_prompt_label": ANSWER_PROMPT_LABEL,
                        "judge_prompt_name": JUDGE_PROMPT_NAME,
                        "judge_prompt_label": JUDGE_PROMPT_LABEL,
                        "judge_model": JUDGE_MODEL,
                        "critical_thresold_score": CRITICAL_THRESOLD_SCORE,
                  },
      }

      langfuse_handler = CallbackHandler()


      def get_token_usage(response: AIMessage) -> dict:

            usagemetadata = response.usage_metadata

            input_tokens = usagemetadata["input_tokens"]
            output_tokens = usagemetadata["output_tokens"]

            total_tokens = usagemetadata["total_tokens"]

            token_usage = {
                  "input_tokens": input_tokens,
                  "output_tokens": output_tokens,
                  "total_tokens": total_tokens
            }

            return token_usage
      

      def load_langfuse_prompt(prompt_name: str, prompt_label: str) -> str:

            # CARREGANDO O PROMPT DE AVALIAÇÃO DO LANGFUSE.
            prompt_client = client.get_prompt(
                  name=prompt_name, # NOME DO PROMPT DE AVALIAÇÃO
                  label=prompt_label # LABEL DO PROMPT DE AVALIAÇÃO
            )

            return prompt_client.prompt # O PROMPT DE AVALIAÇÃO É O PROMPT DO fSISTEMA. PARA QUE O PROMPT APAREÇA NA UI.
      
      
      def generate_model_answer(prompt: str, question: str, context: str) -> tuple:

            from langchain_openai import ChatOpenAI 
            from langchain_core.prompts import PromptTemplate
            from langchain_core.output_parsers import JsonOutputParser
            import json

            template = prompt            
            
            parseador = JsonOutputParser(pydantic_object=OutputSchema)
                       
            prompt_template = PromptTemplate(
                                                template=template,
                                                input_variables=["context", "question"],
                                                partial_variables={"formatador da saida":  parseador.get_format_instructions()} # O PARSEADOR VAI SER INJETADO NO PROMPT TEMPLATE PARA SER USADO DENTRO DO TEMPLATE DE PROMPT, O QUE PERMITE QUE O LLM FORMATE A RESPOSTA DE ACORDO COM O ESQUEMA DEFINIDO PELO PARSEADOR.                                                                          
                                            )
           
            llm = ChatOpenAI(
                                    #model_name="openrouter/free",
                                    #base_url="https://openrouter.ai/api/v1",
                                    model=ANSWER_MODEL,                   
                                    api_key=getenv("API_KEY"),
                                    #api_key=getenv("API_KEY_OPENROUTER"),                        
                                    reasoning_effort="high", #reasoning_effort="none", # PARA O VALOR DE TEMPERATURA 0 NO GPT-6-LUNA
                                    temperature=0 # PARA TORNAR AS RESPOSTAS MAIS PRECISAS E MENOS CRIATIVAS, O QUE É IMPORTANTE QUANDO SE TRATA DE RESPONDER PERGUNTAS COM BASE EM DOCUMENTOS. 
                                    # GPT-6 Não aceita temperatura=0.                 
                              )           
            
           
            response = (prompt_template |llm).invoke({"question": question, "context": context}, config={"callbacks": [langfuse_handler]})
            
            token_usage = get_token_usage(response)
            
            output = parseador.parse(response.content) # O PARSEADOR VAI PEGAR A RESPOSTA DO LLM E TRANSFORMAR EM UM OBJETO PYDANTIC, 
                                                       # O QUE PERMITE QUE A RESPOSTA SEJA VALIDADA DE ACORDO COM O ESQUEMA DEFINIDO PELO PARSEADOR.

            answer = json.dumps(output, indent=2, ensure_ascii=False)

            return answer, token_usage
      

      def generate_judge_answer(prompt: str, question: str, model_answer: str, context: dict) -> tuple:
            
            # CHAMANDO O MODELO
            template = ChatPromptTemplate.from_messages([
                        ("system", prompt),
                        ("user", "Pergunta: {question}\nResposta do modelo: {model_answer}\nContexto: {context}")
            ])

            llm = ChatOpenAI(
                              model_name=JUDGE_MODEL, # NOME DO MODELO DE JULGAMENTO
                              api_key=getenv("API_KEY")
                             )

            response = (template |llm).invoke(
                                                {"question": question, "context": context, "model_answer": model_answer},
                                                config={"callbacks": [langfuse_handler]}
                                             ) #|StrOutputParser()

            token_usage = get_token_usage(response)

            answer = response.content

            reason = re.findall(r"(?m)^REASON:[ \t]*(.+)$", answer)[0]
            score = int(re.findall(r'SCORE: [0-9]', answer)[0].split("SCORE: ")[1])

            return reason, score, token_usage


      with propagate_attributes(**span_attributes), root_span.start_as_current_observation(
            as_type="span",
            name="load-prompt"
      ) as load_prompt_span:

                  answer_prompt = load_langfuse_prompt(ANSWER_PROMPT_NAME, ANSWER_PROMPT_LABEL)
                  judge_prompt = load_langfuse_prompt(JUDGE_PROMPT_NAME, JUDGE_PROMPT_LABEL)

                  load_prompt_span.update(
                        input={
                                    "answer_prompt": {"prompt_name": ANSWER_PROMPT_NAME, "prompt_label": ANSWER_PROMPT_LABEL},
                                    "judge_prompt": {"prompt_name": JUDGE_PROMPT_NAME, "prompt_labe": JUDGE_PROMPT_LABEL}
                              },
                        output={"answer_prompt": answer_prompt, "judge_prompt": judge_prompt}
                  )                  

      class AgenteRag:
            
            def __init__(self):
                              
                  # -------------------------------------------------------
                  # Cache nativo do LangChain (InMemoryCache)
                  # -------------------------------------------------------
                  self.__set_memory() # ATIVA O CACHE DO LANGCHAIN


            def query(self, question: str, context: dict) -> str:      
                  
                  import json
                  from langchain_core.exceptions import OutputParserException                                 

                  try: 

                        with propagate_attributes(**span_attributes), root_span.start_as_current_observation(
                              as_type="generation",
                              name="llm-answer-generation"
                        ) as answer_generation_span:                      

                              answer, token_usage = generate_model_answer(answer_prompt, question, context)                              

                              # DADOS OBTIDOS DO LANGFUSE
                              #
                              # MODELO GPT-5.4-MINI: CUSTO DE ENTRADA DO MODELO DE RESPOSTA = 0.000000750 USD POR TOKEN
                              # MODELO GPT-5.4-MINI: CUSTO DE SAÍDA DO MODELO DE RESPOSTA = 0.000004500 USD POR TOKEN
                              model_input_cost = token_usage["input_tokens"] * 0.000000750 # CUSTO DE ENTRADA DO MODELO DE RESPOSTA
                              model_output_cost = token_usage["output_tokens"] * 0.000004500 # CUSTO DE SAÍDA DO MODELO DE RESPOSTA

                              answer_generation_span.update(
                                                                  input={"question": question, "context": context},
                                                                  output={"answer": json.loads(answer)["answer"]},
                                                                  usage_details={ # EXIBE O USO DE TOKENS NA UI DO LANGFUSE PARA ESSE SPAN DE GERAÇÃO
                                                                         "input_tokens": token_usage["input_tokens"], 
                                                                         "output_tokens": token_usage["output_tokens"], 
                                                                         "total_tokens": token_usage["total_tokens"]
                                                                  },
                                                                  # EXIBE O CUSTO DE USO DO MODELO NA UI DO LANGFUSE PARA ESSE SPAN DE GERAÇÃO
                                                                  cost_details={"input_cost": model_input_cost, "output_cost": model_output_cost, "total_cost": model_input_cost + model_output_cost}
                                                            )
                        
                        with propagate_attributes(**span_attributes), root_span.start_as_current_observation(
                              as_type="span",
                              name="evaluation"
                        ) as evaluation_span:

                              with evaluation_span.start_as_current_observation(
                                          as_type="generation",
                                          name="llm-judge-answer-generation"
                                    ) as judge_answer_generation_span:

                                          judge_reason, judge_score, token_usage = generate_judge_answer(judge_prompt, question, json.loads(answer)["answer"], context)

                                          judge_answer_generation_span.update(
                                                input={"prompt": judge_prompt, "question": question, "model_answer": json.loads(answer)["answer"], "context": context},
                                                output={"judge_reason": judge_reason, "judge_score": judge_score}
                                          )

                              with evaluation_span.start_as_current_observation(
                                          as_type="span",
                                          name="severity-calculate",
                                    ) as severity_calcute_span:

                                          if judge_score < CRITICAL_THRESOLD_SCORE:
                                                severity = "critical"

                                          elif judge_score == CRITICAL_THRESOLD_SCORE:
                                                severity = "medium"

                                          elif judge_score > CRITICAL_THRESOLD_SCORE:
                                                severity = "OK"                                                      

                                          severity_calcute_span.update(
                                                input={"judge_score": judge_score, "critical_thresold_score": CRITICAL_THRESOLD_SCORE},
                                                output={"severity": severity}
                                          )

                              if severity in ["critical", "medium"]:
                                    with evaluation_span.start_as_current_observation(
                                          as_type="event",
                                          name="severity-event",
                                          input={"severity": severity}
                                    ):
                                          pass

                        root_span.update(
                                          input={"question": question, "model_answer": json.loads(answer)["answer"], "context": context, "judge_score": judge_score, "critical_thresold_score": CRITICAL_THRESOLD_SCORE},
                                          output={"severity": severity, "judge_reason": judge_reason}
                                        )                  

                        return answer
                              

                  except (json.JSONDecodeError, OutputParserException) as e:
                        # TENTA EXTRAIR O JSON DE DENTRO DA RESPOSTA USANDO EXPRESSÃO REGULAR
                        match = re.search(r"\{.*?\}", str(answer), re.DOTALL) # A FLAG re.DOTALL 
                                                                              # PERMITE QUE O PONTO (.) NA EXPRESSÃO REGULAR 
                                                                              # CORRESPONDA A QUALQUER CARACTERE, INCLUINDO 
                                                                              # QUEBRAS DE LINHA, O QUE É ÚTIL PARA EXTRAIR JSONS 
                                                                              # MULTILINHA.
                        if match:
                              result = json.dumps(match.group().strip())
                        else:
                              # SE NÃO ENCONTRAR JSON, CRIA UMA ESTRUTURA PADRÃO
                              result = {
                                    "answer": "Desculpe, não tenho informações suficientes para responder a essa pergunta",
                                    "type": "text"
                              }

                              root_span.update(
                                                input={"question": question, "model_answer": result["answer"], "context": context, "judge_score": judge_score, "critical_thresold_score": CRITICAL_THRESOLD_SCORE},
                                                output={"severity": severity, "judge_reason": judge_reason}
                                              )

                              return result           
                  
                  
            def __set_memory(self):

                  cache = InMemoryCache()

                  set_llm_cache(cache) 
                  print("Memória personalizada ativada para iniciar uma nova conversa com um histórico específico.\n")      
             

      client.flush() # PARA GARANTIR QUE NÃO VAMOS PERDER NENHUM DADO ANTES DE TERMINAR A APLICAÇÃO OU EM CASO DE ERRO.
                     # E QUE TUDO SERÁ ENVIADO PARA A STORAGE, PARA SER CONSUMIDO NA UI


      if __name__ == "__main__":

            inicio = time() # Marca o tempo inicial

            agente = AgenteRag() # INICIA O AGENTE COM O CACHE ATIVO PARA APROVEITAR O BANCO DE DADOS VETORIAL JÁ CRIADO. SE O CACHE ESTIVER DESATIVADO, O BANCO DE DADOS VETORIAL VAI SER RECRIADO DO ZERO, O QUE PODE DEMORAR MUITO MAIS PARA RESPONDER A PRIMEIRA PERGUNTA.

            # PERGUNTAS PARA TESTAR O AGENTE
            """     print(agente.query("Não encontrei um seguro que eu contratei. O que fazer?"),"\n")
            fim = time() # Marca o tempo final
            #print(f"\nTempo total de execução: {fim - inicio:.2f} segundos\n")

            inicio = time() # Marca o tempo inicial
            print(agente.query("Como devo proceder caso tenha meu celular roubado ?"),"\n")
            fim = time() # Marca o tempo final
            #print(f"\nTempo total de execução: {fim - inicio:.2f} segundos\n") """

            print("Resposta do agente:\n", agente.query(question="Qual é a razão social ?", context={"filename": "Testando"}))

            fim = time() # Marca o tempo final
            
            client.flush()

            print(f"\nTempo total de execução: {fim - inicio:.2f} segundos\n")