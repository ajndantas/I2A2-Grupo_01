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

from langfuse import get_client, propagate_attributes # IMPORTANDO A FUNÇÃO PARA PROPAGAR ATRIBUTOS PARA OS SPANS FILHOS. ISSO É ÚTIL PARA FILTRAR OS SPANS NA UI. 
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

      langfuse_handler = CallbackHandler()


      def get_token_usage(response: AIMessage) -> dict:

            usagemetadata = response.usage_metadata

            total_input_tokens = usagemetadata["input_tokens"]
            total_output_tokens = usagemetadata["output_tokens"]

            total_tokens = usagemetadata["total_tokens"]

            token_usage = {
                  "total_input_tokens": total_input_tokens,
                  "total_output_tokens": total_output_tokens,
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
      

      def generate_judge_answer(prompt: str, question: str, model_answer: str, context: dict) -> tuple:

            langfuse_handler = CallbackHandler() # O CALLBACK DO LANGFUSE VAI CAPTURAR TODOS OS ARGUMENTOS DENTRO DE CHAMADA AO MODELO E ENVIAR PARA O LANGFUSE.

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
      

      propagated_span = propagate_attributes( # DEFININDO OS ATRIBUTOS QUE SERÃO PROPAGADOS PARA OS SPANS FILHOS.
                                   # PARA QUE HAJA ESSA PROPAGAÇÃO, É NECESSÁRIO QUE EXISTA IDENTAÇÃO ENTRE O SPAN ROOT E OS SPANS FILHOS,
                                   # OU SEJA, OS SPANS FILHOS PRECISAM ESTAR DENTRO DO SPAN ROOT.

            session_id="monitoring-session-123", # SIMULANDO UMA SESSÃO DE EXECUÇÃO. PARA QUE POSSAMOS FILTRAR OS SPANS POR SESSÃO NA UI.
            user_id="id-123", # SIMULANDO UM USUÁRIO. PARA QUE POSSAMOS FILTRAR OS SPANS POR USUÁRIO NA UI.
            tags=["agente_docfiscais", "llm-as-judge-monitoring"], # SIMULANDO TAGS. PARA QUE POSSAMOS FILTRAR OS SPANS POR TAGS NA UI.
            metadata={ # SIMULANDO METADADOS. PARA QUE POSSAMOS FILTRAR OS SPANS POR METADADOS NA UI.
                         "version" : "V1",
                         "answer_model": ANSWER_MODEL,
                         "answer_prompt_name" : ANSWER_PROMPT_NAME,
                         "answer_prompt_label" : ANSWER_PROMPT_LABEL,
                         "judge_prompt_name" : JUDGE_PROMPT_NAME,
                         "judge_prompt_label" : JUDGE_PROMPT_LABEL,
                         "judge_model": JUDGE_MODEL,
                         "critical_thresold_score": CRITICAL_THRESOLD_SCORE
                     }

      )            

      with root_span.start_as_current_observation(
                  as_type="span",
                  name="load-prompt",
                  user_id = propagated_span.__getattribute__("user_id"),
                  tags=propagated_span.__getattribute__("tags"),
                  metadata=propagated_span.__getattribute__("metadata")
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

                        # TÉCNICA DE LAZY IMPORTING PARA CARREGAR AS DEPENDÊNCIAS APENAS QUANDO FOR NECESSÁRIO, O QUE PODE MELHORAR A PERFORMANCE DO PROGRAMA.
                        from langchain_openai import ChatOpenAI 
                        from langchain_core.prompts import PromptTemplate
                        from langchain_core.output_parsers import JsonOutputParser

                        template = answer_prompt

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
                        

                        self.__qa_chain = prompt_template | llm | parseador

            
                  def query(self, question: str, context: dict) -> str:      
                        
                        import json
                        from langchain_core.exceptions import OutputParserException

                        #with open(f"{ENV_PATH}/rag_docs/extracted_text.txt", "r", encoding="utf-8") as f:
                        #    context = f.read()               

                        try: 

                              with root_span.start_as_current_observation(
                                    as_type="generation",
                                    name="llm-answer-generation",
                                    user_id = propagated_span.__getattribute__("user_id"),
                                    tags=propagated_span.__getattribute__("tags"),
                                    metadata=propagated_span.__getattribute__("metadata")
                              ) as answer_generation_span:
                                    
                                    #output = self.__qa_chain.invoke({"question": question, "context": context})
                                    output = self.__qa_chain.invoke(
                                                                        {
                                                                              "question": question, 
                                                                              "context": context
                                                                        },

                                                                        config={"callbacks": [langfuse_handler]}
                                                                  ) 
                                    
                                    print("Saída: \n",output)

                                    answer = ""
                                    
                                    answer = json.dumps(output, indent=2, ensure_ascii=True)

                                    answer_generation_span.update(
                                                                        input={"question": question, "context": context},
                                                                        output={"answer": answer}
                                                                  )

                                    with root_span.start_as_current_observation(
                                          as_type="span",
                                          name="evaluation-pipeline",
                                          user_id = propagated_span.__getattribute__("user_id"),
                                          tags=propagated_span.__getattribute__("tags"),
                                          metadata=propagated_span.__getattribute__("metadata")
                                    ) as evaluation_span:
                                    
                                          with evaluation_span.start_as_current_observation(
                                                as_type="generation",
                                                name="llm-judge-answer-generation"
                                          ) as judge_answer_generation_span:

                                                judge_reason, judge_score, token_usage = generate_judge_answer(judge_prompt, question, answer, context)

                                                judge_answer_generation_span.update(
                                                      input={"prompt": judge_prompt, "question": question, "model_answer": answer, "context": context},
                                                      output={"judge_reason": judge_reason, "judge_score": judge_score}
                                                )

                                          with evaluation_span.start_as_current_observation(
                                                as_type="span",
                                                name="severity-calculate",
                                                user_id = propagated_span.__getattribute__("user_id"),
                                                tags=propagated_span.__getattribute__("tags"),
                                                metadata=propagated_span.__getattribute__("metadata")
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
                                                                                          

                                    return answer
                                    

                        except (json.JSONDecodeError, OutputParserException) as e:
                                    # TENTA EXTRAIR O JSON DE DENTRO DA RESPOSTA USANDO EXPRESSÃO REGULAR
                                    match = re.search(r"\{.*?\}", str(output), re.DOTALL) # A FLAG re.DOTALL 
                                                                                          # PERMITE QUE O PONTO (.) NA EXPRESSÃO REGULAR 
                                                                                          # CORRESPONDA A QUALQUER CARACTERE, INCLUINDO 
                                                                                          # QUEBRAS DE LINHA, O QUE É ÚTIL PARA EXTRAIR JSONS 
                                                                                          # MULTILINHA.
                                    if match:
                                          result = json.dumps(match.group().strip())
                                    else:
                                          # SE NÃO ENCONTRAR JSON, CRIA UMA ESTRUTURA PADRÃO
                                          result = {
                                                "pergunta": question,
                                                "resposta": str(output['resposta']),
                                                "tipo": "text"
                                          }

                                    return result                
                  

                  def __set_memory(self):

                        cache = InMemoryCache()

                        set_llm_cache(cache) 
                        print("Memória personalizada ativada para iniciar uma nova conversa com um histórico específico.\n")

      
      root_span.update()

      client.flush() # PARA GARANTIR QUE NÃO VAMOS PERDER NENHUM DADO ANTES DE TERMINAR A APLICAÇÃO OU EM CASO DE ERRO.
                     # E QUE TUDO SERÁ ENVIADO PARA A STORAGE, PARA SER CONSUMIDO NA UI


# CÓDIGO PARA WARM UP PARA CRIAR O BANCO DE DADOS VETORIAL 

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

      print(agente.query(question="Qual é a razão social ?", context={"filename": "Testando"}))

      fim = time() # Marca o tempo final

      print(f"\nTempo total de execução: {fim - inicio:.2f} segundos\n")