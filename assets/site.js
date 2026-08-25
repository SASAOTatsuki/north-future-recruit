
document.addEventListener("DOMContentLoaded", () => {
  const header = document.querySelector(".site-header");
  const toggle = document.querySelector(".mobile-toggle");
  if (toggle && header) {
    toggle.addEventListener("click", () => {
      header.classList.toggle("open");
      toggle.setAttribute("aria-expanded", header.classList.contains("open") ? "true" : "false");
    });
  }

  const buttons = document.querySelectorAll(".filter-btn");
  const jobs = document.querySelectorAll(".job-card");
  buttons.forEach(btn => {
    btn.addEventListener("click", () => {
      buttons.forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      const filter = btn.dataset.filter;
      jobs.forEach(job => {
        const tags = (job.dataset.category || "").split(" ");
        job.dataset.hidden = String(filter !== "all" && !tags.includes(filter));
      });
    });
  });

  const copyButton = document.querySelector("[data-copy-email]");
  const emailAddress = document.querySelector("[data-email-address]");
  const copyStatus = document.querySelector("[data-copy-status]");
  if (copyButton && emailAddress && copyStatus) {
    copyButton.addEventListener("click", async () => {
      const email = emailAddress.textContent.trim();
      try {
        await navigator.clipboard.writeText(email);
        copyStatus.textContent = "メールアドレスをコピーしました。";
      } catch (error) {
        copyStatus.textContent = "自動コピーできませんでした。アドレスを選択してコピーしてください。";
      }
    });
  }

});
