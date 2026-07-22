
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

  const generateBtn = document.querySelector("#generateMotivation");
  if (generateBtn) {
    generateBtn.addEventListener("click", () => {
      const interest = document.querySelector("#interest").value;
      const strength = document.querySelector("#strength").value;
      const style = document.querySelector("#style").value;
      const result = document.querySelector("#motivationResult");
      const reasons = {
        enterprise: "大手SIerや全国企業との協業を通じて、社会を支える大規模システムに携われる点",
        product: "自社サービスを企画から改善まで育て、利用者の声を次の機能につなげられる点",
        nearshore: "札幌にいながら全国規模の案件に参加し、地域に根差して専門性を高められる点",
        data: "クラウド・AI・データ分析を使い、企業や地域の意思決定を支援できる点",
        web: "デザインと技術の両面から、利用者に伝わるデジタル体験を設計できる点",
        regional: "自治体・観光・教育など北海道の課題に、ITと対話で向き合える点"
      };
      const strengths = {
        learn: "新しい知識を継続して学び、試した内容を周囲に共有できる",
        team: "相手の意見を聞き、役割を調整しながらチームで成果を出せる",
        improve: "小さな不便を見つけ、より良い方法を考えて改善を続けられる",
        communicate: "専門的な内容を相手に合わせて整理し、分かりやすく伝えられる",
        create: "利用者の立場から発想し、形になるまで粘り強く工夫できる"
      };
      const styles = {
        local: "北海道に生活基盤を置きながら、全国の仕事に挑戦したい",
        upstream: "要件整理や企画など、相手の課題を言語化する段階から関わりたい",
        craft: "設計・実装・検証を積み重ね、技術で品質を高めたい",
        grow: "研修やOJTを活用し、複数分野を経験しながら適性を広げたい"
      };
      const text =
`私が貴社を志望する理由は、${reasons[interest]}に魅力を感じたためです。
学校での学習や制作を通じて、私は「${strengths[strength]}」ことを自分の強みとして培ってきました。
入社後は、${styles[style]}と考えています。まずは基礎技術と業務理解を着実に身につけ、将来的にはお客様や利用者の課題を整理し、チームと協力して解決策を形にできる人材を目指します。

※この文章は下書きです。授業・制作・アルバイト等の具体的な経験を1つ加え、自分の言葉に直してください。`;
      result.textContent = text;
    });
  }
});
