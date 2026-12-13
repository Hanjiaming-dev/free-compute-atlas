#!/usr/bin/env python3
"""Generate docs/index.html and the README table from data/platforms.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "platforms.json").read_text(encoding="utf-8"))

LEVELS = {
    "tested": ("实测", "tested"),
    "official": ("官方", "official"),
    "unverified": ("待复核", "unverified"),
    "pitfall": ("避坑", "pitfall"),
}
TAG_LABELS = {
    "nocard": "无需信用卡",
    "china": "国内直连",
    "agent": "AI 可调用",
    "student": "学生专属",
    "gpu": "有 GPU",
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build_html():
    payload = json.dumps(DATA, ensure_ascii=False)
    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>免费算力地图 · Free Compute Atlas</title>
<meta name="description" content="面向中国大陆学生的正规免费算力清单：额度、绑卡要求、国内访问、AI 可调用性与过期时间，每条标注核查方式。">
<style>
:root{--bg:#f4f6f7;--surface:#ffffff;--ink:#1d2a30;--muted:#5c6f77;--line:#dbe4e8;--accent:#256d85;--warm:#c47b3a}
@media(prefers-color-scheme:dark){:root{--bg:#12191c;--surface:#1a2429;--ink:#e6eef1;--muted:#9db2ba;--line:#2b3a41;--accent:#6fc3d9;--warm:#e0a05c}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
main{max-width:860px;margin:0 auto;padding:40px 20px 64px}
h1{font-size:30px;margin:0 0 8px;letter-spacing:.5px}
h1 .en{color:var(--muted);font-size:17px;font-weight:500}
.lede{color:var(--muted);line-height:1.75;margin:0 0 6px;max-width:44em}
.updated{color:var(--warm);font-size:13px;font-weight:600;margin:0 0 26px}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px}
.filters button{padding:8px 16px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--ink);font-size:14px;cursor:pointer}
.filters button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.filters button.on{background:var(--accent);border-color:var(--accent);color:#fff;font-weight:700}
.count{color:var(--muted);font-size:13px;margin:10px 0 18px}
.row{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:18px 20px;margin-bottom:12px}
.top{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap}
.name{font-size:17px;font-weight:750}
.name a{color:inherit;text-decoration:none}
.name a:hover{color:var(--accent);text-decoration:underline}
.cat{color:var(--muted);font-size:12.5px;margin-left:8px;font-weight:500}
.badge{font-size:11.5px;font-weight:700;padding:3px 10px;border-radius:999px;white-space:nowrap}
.b-tested{background:#e2f0e6;color:#17663a}.b-official{background:#e3edf5;color:#1d5a8a}
.b-unverified{background:#f7ecd4;color:#8a5d10}.b-pitfall{background:#f6e0dc;color:#9c2b1d}
@media(prefers-color-scheme:dark){.b-tested{background:#17301f;color:#7dd79a}.b-official{background:#1c2f42;color:#8fc3e8}.b-unverified{background:#3a2f10;color:#fdd663}.b-pitfall{background:#3d1d1a;color:#f2b8b5}}
.quota{font-size:15px;line-height:1.7;margin:10px 0 0}
.meta{color:var(--muted);font-size:13.5px;line-height:1.75;margin:8px 0 0}
.meta b{color:var(--ink);font-weight:650}
.tags{margin-top:12px;display:flex;gap:6px;flex-wrap:wrap}
.tag{font-size:11.5px;padding:3px 9px;border-radius:6px;background:var(--bg);color:var(--muted);border:1px solid var(--line)}
footer{color:var(--muted);font-size:13px;line-height:1.8;margin-top:36px;border-top:1px solid var(--line);padding-top:18px}
footer a{color:var(--accent)}
@media(max-width:560px){main{padding:26px 14px 48px}h1{font-size:24px}.row{padding:15px 16px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<main>
<h1>免费算力地图 <span class="en">Free Compute Atlas</span></h1>
<p class="lede">面向中国大陆学生的正规免费算力清单。每个平台写清额度、绑卡要求、国内能不能直连、AI 能不能调用、什么时候过期，并标注核查方式：实测、官方、待复核，还是避坑。</p>
<p class="updated">数据更新于 __UPDATED__ · 共 __COUNT__ 个平台</p>
<div class="filters" id="filters"></div>
<p class="count" id="count"></p>
<div id="list"></div>
<footer>
<p>只收录正规渠道，不含多账号、绕验证等玩法。额度以各平台官网实时页面为准；发现信息过期，欢迎到 GitHub 仓库提 issue 或 PR。</p>
<p>数据文件：<a href="https://github.com/Hanjiaming-dev/free-compute-atlas/blob/main/data/platforms.json">data/platforms.json</a>（结构化 JSON，可直接被程序和 AI agent 读取）</p>
</footer>
</main>
<script>
var DATA=__PAYLOAD__;
var LEVELS={tested:"实测",official:"官方",unverified:"待复核",pitfall:"避坑"};
var TAGS={nocard:"无需信用卡",china:"国内直连",agent:"AI 可调用",student:"学生专属",gpu:"有 GPU"};
var FILTERS=[["all","全部"],["nocard","无需信用卡"],["china","国内直连"],["agent","AI 可调用"],["student","学生专属"],["gpu","有 GPU"]];
var current="all";
function esc(s){return s.replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function render(){
  document.querySelectorAll("#filters button").forEach(function(b){b.classList.toggle("on",b.dataset.f===current);});
  var rows=DATA.platforms.filter(function(p){return current==="all"||p.tags.indexOf(current)>=0;});
  document.getElementById("count").textContent="当前显示 "+rows.length+" 个平台";
  document.getElementById("list").innerHTML=rows.map(function(p){
    var v=p.verification;
    return '<article class="row"><div class="top"><span class="name"><a href="'+p.url+'" target="_blank" rel="noopener">'+esc(p.name)+'</a><span class="cat">'+esc(p.category)+'</span></span>'
      +'<span class="badge b-'+v.level+'">'+LEVELS[v.level]+" · "+v.date+'</span></div>'
      +'<p class="quota">'+esc(p.quota)+'</p>'
      +'<p class="meta"><b>门槛</b> '+esc(p.requirements)+'　<b>适合</b> '+esc(p.best_for)+'<br><b>注意</b> '+esc(p.caveats)+'<br><b>核查</b> '+esc(v.note)+'</p>'
      +'<div class="tags">'+p.tags.map(function(t){return '<span class="tag">'+TAGS[t]+'</span>';}).join("")+'</div></article>';
  }).join("");
}
var box=document.getElementById("filters");
FILTERS.forEach(function(f){
  var b=document.createElement("button");b.textContent=f[1];b.dataset.f=f[0];
  b.addEventListener("click",function(){current=f[0];render();});
  box.appendChild(b);
});
render();
</script>
</body>
</html>
"""
    html = (html.replace("__PAYLOAD__", payload)
                .replace("__UPDATED__", DATA["updated_at"])
                .replace("__COUNT__", str(len(DATA["platforms"]))))
    (ROOT / "docs" / "index.html").write_text(html, encoding="utf-8")


def build_readme_table():
    lines = [
        "| 平台 | 免费额度 | 门槛 | 标签 | 核查 |",
        "|---|---|---|---|---|",
    ]
    for p in DATA["platforms"]:
        v = p["verification"]
        tags = "、".join(TAG_LABELS[t] for t in p["tags"])
        lines.append(
            f"| [{p['name']}]({p['url']}) | {p['quota']} | {p['requirements']} "
            f"| {tags} | {LEVELS[v['level']][0]} {v['date']} |"
        )
    table = "\n".join(lines)
    readme_path = ROOT / "README.md"
    text = readme_path.read_text(encoding="utf-8")
    start, end = "<!-- TABLE:START -->", "<!-- TABLE:END -->"
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    readme_path.write_text(f"{head}{start}\n{table}\n{end}{tail}", encoding="utf-8")


if __name__ == "__main__":
    build_html()
    build_readme_table()
    print(f"built docs/index.html and README table for {len(DATA['platforms'])} platforms")
