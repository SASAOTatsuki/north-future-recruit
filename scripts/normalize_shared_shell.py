from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent

HEADER = '''<header class="site-header">
  <div class="header-inner">
    <a class="logo" href="index.html" aria-label="株式会社ノースフューチャー 採用トップ">
      <span class="logo-mark">NF</span>
      <span class="logo-copy">株式会社ノースフューチャー<small>GRADUATE RECRUITING 2028</small></span>
    </a>
    <button class="mobile-toggle" aria-expanded="false" type="button">メニュー</button>
    <nav class="main-nav" aria-label="メインナビゲーション">
      <a class="nav-link" href="recruit.html">採用トップ</a>
      <a class="nav-link" href="business.html">事業</a>
      <a class="nav-link" href="jobs.html">仕事</a>
      <a class="nav-link" href="people.html">人・環境</a>
      <a class="nav-link" href="recruit.html#requirements">募集要項</a>
      <a class="nav-link" href="selection.html">選考</a>
      <a class="nav-link" href="faq.html">FAQ</a>
    </nav>
    <a class="header-cta" href="entry.html">応募方法</a>
  </div>
</header>'''

FOOTER = '''<footer class="site-footer"><div class="footer-inner"><div class="footer-grid">
  <div><h3>株式会社ノースフューチャー</h3><p>札幌から、企業と地域の仕事を支える架空のIT企業です。</p><p>採用窓口：dummy@sapporo-mirai.ac.jp<br>代表電話：011-231-7085</p></div>
  <div><h4>会社・事業</h4><a href="company.html">会社概要</a><a href="business.html">事業紹介</a><a href="numbers.html">数字で見る</a></div>
  <div><h4>仕事・環境</h4><a href="jobs.html">募集職種</a><a href="people.html">社員・仕事</a><a href="culture.html">働く環境</a><a href="training.html">育成・キャリア</a></div>
  <div><h4>採用情報</h4><a href="recruit.html#requirements">募集要項</a><a href="selection.html">選考の流れ</a><a href="faq.html">よくある質問</a><a href="entry.html">応募方法</a></div>
</div><div class="footer-bottom"><span>© 2028 North Future Co., Ltd. Fictional training material.</span><span><a href="sitemap.html">サイトマップ</a></span></div></div></footer>'''

TRAINING_BANNER_OLD = "このWebサイトは授業演習用に作成した架空の企業サイトです。実在する企業・求人とは関係ありません。"
TRAINING_BANNER_NEW = "このサイトは授業演習用に作成した架空の企業・採用サイトです。実在する企業・求人とは関係ありません。"


def with_newlines(fragment: str, source: str) -> str:
    return fragment.replace("\n", "\r\n") if "\r\n" in source else fragment


def normalize_root_pages() -> None:
    for path in sorted(ROOT.glob("*.html")):
        source = path.read_bytes().decode("utf-8")
        updated = re.sub(
            r'<header class="site-header">.*?</header>',
            with_newlines(HEADER, source),
            source,
            count=1,
            flags=re.DOTALL,
        )
        updated = re.sub(
            r'<footer class="site-footer">.*?</footer>',
            with_newlines(FOOTER, source),
            updated,
            count=1,
            flags=re.DOTALL,
        )
        updated = updated.replace(TRAINING_BANNER_OLD, TRAINING_BANNER_NEW)
        updated = updated.replace(">エントリーする</a>", ">応募方法を確認</a>")
        updated = updated.replace(">採用エントリー</a>", ">応募方法を確認</a>")
        updated = updated.replace(">エントリー</a>", ">応募方法</a>")
        updated = updated.replace("エントリーページ", "応募方法ページ")
        updated = updated.replace("エントリー後", "応募後")
        updated = updated.replace("エントリー時", "応募時")
        if updated != source:
            path.write_bytes(updated.encode("utf-8"))
            print(path.relative_to(ROOT))


def remove_mailto_links() -> None:
    pattern = re.compile(
        r'<a(?P<attrs>[^>]*?)href="mailto:dummy@sapporo-mirai\.ac\.jp(?:\?[^\"]*)?"(?P<tail>[^>]*)>dummy@sapporo-mirai\.ac\.jp</a>',
        flags=re.IGNORECASE,
    )
    for path in sorted(ROOT.rglob("*.html")):
        source = path.read_bytes().decode("utf-8")
        updated = pattern.sub('<span class="email-inline">dummy@sapporo-mirai.ac.jp</span>', source)
        if updated != source:
            path.write_bytes(updated.encode("utf-8"))
            print(path.relative_to(ROOT))


if __name__ == "__main__":
    normalize_root_pages()
    remove_mailto_links()
