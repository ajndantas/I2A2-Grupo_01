(() => {
  const filterButtons = document.querySelectorAll("[data-filter]");
  const projectCards = document.querySelectorAll("[data-project-card]");

  if (filterButtons.length && projectCards.length) {
    filterButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const selected = btn.getAttribute("data-filter");

        filterButtons.forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");

        projectCards.forEach((card) => {
          const stackText = (card.getAttribute("data-stack") || "").toLowerCase();
          const show = selected === "all" || stackText.includes(selected.toLowerCase());
          card.style.display = show ? "flex" : "none";
        });
      });
    });
  }

  const copyBtn = document.querySelector("[data-copy-email]");
  if (copyBtn) {
    copyBtn.addEventListener("click", async () => {
      const email = copyBtn.getAttribute("data-copy-email");
      if (!email) return;
      try {
        await navigator.clipboard.writeText(email);
        const original = copyBtn.textContent;
        copyBtn.textContent = "E-mail copiado!";
        setTimeout(() => {
          copyBtn.textContent = original;
        }, 1800);
      } catch {
        // Fallback silencioso se o navegador bloquear clipboard
      }
    });
  }
})();
