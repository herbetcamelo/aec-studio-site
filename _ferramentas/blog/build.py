import re, pathlib, json
HERE = pathlib.Path(__file__).resolve().parent
QUIZ = (HERE / "quiz.html").read_text(encoding="utf-8")
root = HERE.parent.parent
tpl = (root / "blog/entidades-mercado-imobiliario-ceara/index.html").read_text(encoding="utf-8")
head, rest = tpl.split("  <article>", 1)
tail = rest.split("  </article>", 1)[1]
author = re.search(r'    <div class="author">.*?</div>\n', rest, re.S).group(0).strip()

extra_css = """
    .legal { background: #fff; border: 1px solid var(--line); border-left: 4px solid var(--blue); border-radius: 10px; padding: 16px 20px; margin: 22px 0; font-family: var(--sans); font-size: 0.95rem; line-height: 1.55; }
    .legal b.t { display: block; font-family: var(--display); color: var(--navy); margin-bottom: 6px; }
    .legal ul { margin-bottom: 0; }
    .hist { font-family: var(--sans); font-size: 0.85rem; color: var(--muted); margin-top: 18px; }
    .quiz { margin: 40px 0; border: 2px solid var(--navy); border-radius: 18px; padding: 24px 22px; font-family: var(--sans); }
    .quiz .k { font-size: 0.75rem; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase; color: var(--copper); }
    .quiz h2 { margin: 6px 0 4px; font-size: 1.35rem; }
    .quiz .sub { color: var(--muted); font-size: 0.92rem; margin-bottom: 14px; }
    .quiz .bar { height: 6px; background: var(--line); border-radius: 3px; margin-bottom: 18px; overflow: hidden; }
    .quiz .bar i { display: block; height: 100%; background: var(--copper); width: 0; transition: width .25s; }
    .quiz .qn { font-size: 0.8rem; color: var(--muted); font-weight: 700; }
    .quiz .qt { font-family: var(--display); font-weight: 700; color: var(--navy); font-size: 1.08rem; line-height: 1.35; margin: 4px 0 14px; }
    .quiz .opts { display: grid; gap: 8px; }
    .quiz .opt { text-align: left; font: inherit; font-size: 0.98rem; padding: 12px 14px; border: 1.5px solid var(--line); border-radius: 10px; background: #fff; color: var(--ink); cursor: pointer; }
    .quiz .opt:hover:not(:disabled) { border-color: var(--blue); }
    .quiz .opt:focus-visible { outline: 3px solid #FBBF24; outline-offset: 2px; }
    .quiz .opt:disabled { cursor: default; }
    .quiz .opt.ok { border-color: #15803D; background: #F0FDF4; color: #14532D; font-weight: 700; }
    .quiz .opt.no { border-color: #B91C1C; background: #FEF2F2; color: #7F1D1D; }
    .quiz .fb { margin-top: 12px; font-size: 0.95rem; line-height: 1.55; padding: 12px 14px; border-radius: 10px; background: var(--bg-alt); }
    .quiz .fb b { color: var(--navy); }
    .quiz .nav { display: flex; justify-content: flex-end; margin-top: 14px; }
    .quiz .btn[disabled] { opacity: .4; cursor: default; }
    .quiz .score { font-family: var(--display); font-weight: 800; font-size: 2rem; color: var(--navy); }
    .hist b { color: var(--navy); margin-right: 6px; }
  </style>"""

import sys
cfg = pathlib.Path(sys.argv[1]).resolve()
posts = json.loads(cfg.read_text(encoding="utf-8"))
for p in posts:
    url = f"https://aecstudio.xyz/blog/{p['slug']}/"
    h = head
    h = re.sub(r"<title>.*?</title>", f"<title>{p['title']} — Blog AEC Studio</title>", h)
    h = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + p["desc"], h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', r"\g<1>" + url, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', r"\g<1>" + p["title"], h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', r"\g<1>" + p["desc"], h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + url, h)
    h = re.sub(r'("headline": ")[^"]*', r"\g<1>" + p["title"], h)
    h = re.sub(r'("datePublished": ")[^"]*', r"\g<1>" + p["date"], h)
    h = re.sub(r'("dateModified": ")[^"]*', r"\g<1>" + p["date"], h)
    h = re.sub(r'("mainEntityOfPage": ")[^"]*', r"\g<1>" + url, h)
    h = h.replace("  </style>", extra_css, 1)
    body = (cfg.parent / p["src"]).read_text(encoding="utf-8").replace("{{AUTHOR}}", author)
    qdata = (cfg.parent / p["quiz"]).read_text(encoding="utf-8")
    body = body.replace("{{QUIZ}}", QUIZ.replace("__DATA__", json.dumps(json.loads(qdata), ensure_ascii=False)))
    out = root / "blog" / p["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(h + "  <article>\n" + body + "  </article>" + tail, encoding="utf-8")
    print("ok", out)
