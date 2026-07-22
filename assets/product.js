
document.addEventListener("DOMContentLoaded", () => {
  const header = document.querySelector(".prod-header");
  const toggle = document.querySelector(".prod-mobile");
  if(toggle && header){
    toggle.addEventListener("click", () => {
      header.classList.toggle("open");
      toggle.setAttribute("aria-expanded", header.classList.contains("open") ? "true" : "false");
    });
  }
  const calc = document.querySelector("#priceCalc");
  if(calc){
    const seats = document.querySelector("#seats");
    const plan = document.querySelector("#plan");
    const result = document.querySelector("#calcResult");
    const run = () => {
      const n = Math.max(1, Number(seats.value || 1));
      const base = Number(plan.value);
      const monthly = base + Math.max(0, n - 5) * Math.round(base * .065);
      result.textContent = `概算：月額 ${monthly.toLocaleString()}円（税込別）／利用人数 ${n}名`;
    };
    seats.addEventListener("input", run);
    plan.addEventListener("change", run);
    run();
  }
});
