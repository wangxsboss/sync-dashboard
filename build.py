# -*- coding: utf-8 -*-
"""生成同步看板 index.html

设计约束：
  * 页面是公开静态页（GitHub Pages），绝不写入任何账号、口令、token；
    凭据统一放本机 D:\\AccountVault\\，页面只给入口地址。
  * 数据全部实测过（2026-12-03），过期/下线项进「归档」折叠区，不占主视图。
"""
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

# 默认输出到看板仓库目录；传参可覆盖（python build.py <out.html>）
OUT = sys.argv[1] if len(sys.argv) > 1 else r"D:\SyncDashboard\index.html"

# ---------------------------------------------------------------- 数据

SERVICES = [
    {"name": "全知资源库 · 客户端下载", "desc": "Windows x64 · 解压即用 · 105.7 MB · 20261213 版",
     "port": "5244", "url": "http://39.106.132.161:5244/shelf/dl/", "state": "on",
     "host": "S", "extra": ("直链下载", "http://39.106.132.161:5244/shelf/dl/quanzhi-ziku-20261213.zip")},
    {"name": "全知资源管理系统", "desc": "网盘聚合 · 百度/夸克/115/123 · 在线播放",
     "port": "28180", "url": "http://120.220.73.186:28180", "state": "on", "host": "A"},
    {"name": "素材台 · 全网素材", "desc": "多平台采集 · 关键词抓取 · 数据落库",
     "port": "28081", "url": "http://120.220.73.186:28081", "state": "on", "host": "A"},
    {"name": "AIWriteX 智能创作", "desc": "选题 → 成稿 → 去 AI 味 → 发布流水线",
     "port": "28097", "url": "http://120.220.73.186:28097", "state": "on", "host": "A"},
    {"name": "WorkBuddy2API", "desc": "账号池调度 · OpenAI 兼容网关 · 用量统计",
     "port": "28098", "url": "http://120.220.73.186:28098", "state": "on", "host": "A"},
    {"name": "WorkBuddy 账号切换", "desc": "多账号登录态切换 · Cookie 维护",
     "port": "28095", "url": "http://120.220.73.186:28095", "state": "on", "host": "A"},
    {"name": "闲鱼自动回复系统", "desc": "订单中枢 · 自动回复 · 商品管理",
     "port": "28099", "url": "http://120.220.73.186:28099", "state": "on", "host": "A"},
    {"name": "节点分流域面板", "desc": "20 个子节点 · 流量/来源 IP 统计",
     "port": "8787 · 内网", "url": "", "state": "check", "host": "A"},
    {"name": "0168 站点", "desc": "香港机 · Cloudflare 代理回源",
     "port": "443", "url": "https://www.0168.cn", "state": "on", "host": "C"},
    {"name": "梦奈主站", "desc": "虚拟主机 · JustNews 主题",
     "port": "80", "url": "http://hk.pk526.com", "state": "on", "host": "D"},
]

SERVERS = [
    {"name": "服务器 S", "ip": "39.106.132.161", "spec": "2 核 1.6G · Ubuntu 24.04 · 40G",
     "role": "全知资源库 OpenList · 客户端下载镜像", "state": "on"},
    {"name": "服务器 A", "ip": "120.220.73.186", "spec": "2 核 2G · 幻话云 NAT",
     "role": "主力：6 个 Web 服务 + 节点面板", "state": "on"},
    {"name": "服务器 C", "ip": "185.242.234.53", "spec": "2 核 2G · 香港将军澳",
     "role": "0168.cn 站点（Cloudflare 回源 8080）", "state": "on"},
    {"name": "服务器 D", "ip": "hk.pk526.com", "spec": "虚拟主机 · 100 MB",
     "role": "梦奈主站 · JustNews", "state": "on"},
]

REPOS_GITCODE = [
    ("workbuddy-archive", "对话归档", "WorkBuddy 全部历史对话"),
    ("obsidian-notes", "笔记镜像", "Obsidian 核心笔记备份"),
    ("sync-dashboard", "看板源码", "本页面自身的源码"),
    ("server-deploy", "一键部署总控", "一条命令拉起全部站点"),
    ("xianyu-system", "闲鱼自动回复系统", "订单中枢 + 管家 · 73 张表"),
    ("mediacrawler", "采集中心", "多平台内容采集 + WebUI"),
    ("wb2api", "模型接口站", "账号池调度 + OpenAI 兼容网关"),
    ("openlist", "网络文件柜", "配置 + SQLite 数据"),
    ("wb-switch", "账号切换台", "多账号切换 WebUI"),
    ("dsh-our-free-model", "免费模型网关", "模型聚合与请求转发"),
    ("shitou-bot", "自动下注器", "石头岛下注脚本 · 无网页"),
    ("odds", "赔率统计", "从进程内存完整还原"),
    ("server-a-code", "A 机整体备份", "旧版：服务器 A 全站打包"),
    ("server-b-code", "B 机整体备份", "旧版：服务器 B 全站打包"),
]

REPOS_GITHUB = [
    ("sync-dashboard", "看板源码", "本页面的 GitHub Pages 源", "公开"),
    ("workbuddy-archive", "对话归档", "WorkBuddy 全部历史对话", "私有"),
]

ARCHIVED = [
    ("服务器 B 183.146.215.78", "便宜云 1核1G · 2026-11-17 到期，已下线；站点已迁至 A 机"),
    ("免费模型网关 18901", "服务已删除，端口不再监听"),
    ("石头岛自动下注 /bot/", "进程已停，入口 404"),
    ("闲鱼工作台 20789", "端口无监听，功能并入 28099"),
    ("addmb.me 域名", "2026-01-04 已过期"),
    ("B 机宝塔 / 面板入口", "随主机下线一并作废"),
]

STATS = {
    "on": sum(1 for s in SERVICES if s["state"] == "on"),
    "check": sum(1 for s in SERVICES if s["state"] == "check"),
    "hosts": len(SERVERS),
    "repos": len(REPOS_GITCODE) + len(REPOS_GITHUB),
}

# ---------------------------------------------------------------- 渲染


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def service_card(s):
    label = {"on": "在线", "check": "待确认", "off": "已下线"}[s["state"]]
    dot = {"on": "dot on", "check": "dot wait", "off": "dot off"}[s["state"]]
    if s["state"] == "on":
        link = '<a class="open" href="%s" target="_blank" rel="noopener">打开</a>' % esc(s["url"])
        if s.get("extra"):  # 可选第二入口：直链下载
            link = ('<span class="acts">%s<a class="open alt" href="%s" target="_blank" '
                    'rel="noopener">%s</a></span>') % (link, esc(s["extra"][1]), esc(s["extra"][0]))
    else:
        link = '<span class="open disabled">%s</span>' % label
    return """
      <article class="svc">
        <div class="svc-hd">
          <h3>%s</h3>
          <span class="badge"><i class="%s"></i>%s</span>
        </div>
        <p class="svc-desc">%s</p>
        <div class="svc-ft">
          <code>%s:%s</code>
          %s
        </div>
      </article>""" % (esc(s["name"]), dot, label, esc(s["desc"]), esc(s["host"]), esc(s["port"]), link)


def server_card(s):
    return """
      <article class="srv">
        <div class="srv-hd"><h3>%s</h3><span class="badge"><i class="dot on"></i>运行中</span></div>
        <p class="srv-ip">%s</p>
        <p class="srv-spec">%s</p>
        <p class="srv-role">%s</p>
      </article>""" % (esc(s["name"]), esc(s["ip"]), esc(s["spec"]), esc(s["role"]))


def repo_list(items, platform):
    base = "https://gitcode.com/chaoshen59/" if platform == "gitcode" else "https://github.com/wangxsboss/"
    rows = []
    for item in items:
        name, title, note = item[0], item[1], item[2]
        vis = item[3] if len(item) > 3 else "私有"
        rows.append("""
        <li>
          <a href="%s%s" target="_blank" rel="noopener"><b>%s</b><span>%s</span></a>
          <em class="vis %s">%s</em>
        </li>""" % (base, esc(name), esc(title), esc(note),
                    "pub" if vis == "公开" else "priv", vis))
    return "\n".join(rows)


def archived_row(title, note):
    return """
        <li><b>%s</b><span>%s</span></li>""" % (esc(title), esc(note))


CSS = """
  :root{
    --bg:#eef1f6; --card:#fff; --line:#e2e7ef; --ink:#111721; --ink2:#414b5a;
    --ink3:#6a7686; --blue:#1257c9; --blue-bg:#e4edfb; --green:#0f7b4a;
    --green-bg:#e3f5ea; --amber:#8a5a00; --amber-bg:#fdf1da; --gray-bg:#eef0f4;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);
    font:14px/1.6 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
  .wrap{max-width:1040px;margin:0 auto;padding:32px 20px 56px}
  header.top{margin-bottom:22px}
  h1{margin:0 0 6px;font-size:24px;letter-spacing:.3px}
  .sub{margin:0;color:var(--ink3);font-size:13px}
  .stats{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
  .stat{background:var(--card);border:1px solid var(--line);border-radius:10px;
    padding:8px 14px;font-size:13px;color:var(--ink2)}
  .stat b{color:var(--ink);font-size:16px;margin-right:4px}
  h2{font-size:15px;margin:34px 0 12px;color:var(--ink2);font-weight:600;
    display:flex;align-items:center;gap:8px}
  h2:after{content:"";flex:1;height:1px;background:var(--line)}
  .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}
  .svc,.srv{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
  .svc{display:flex;flex-direction:column}
  .svc-hd,.srv-hd{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
  .svc h3,.srv h3{margin:0;font-size:15px}
  .svc-desc{margin:6px 0 10px;color:var(--ink3);font-size:12.5px;min-height:34px}
  .svc-ft{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:auto}
  .svc-ft code{font-size:12px;color:var(--ink3);background:var(--gray-bg);
    border-radius:6px;padding:2px 7px}
  .badge{display:inline-flex;align-items:center;gap:6px;font-size:12px;
    padding:3px 9px;border-radius:999px;background:var(--green-bg);color:var(--green);white-space:nowrap}
  .dot{width:7px;height:7px;border-radius:50%;background:var(--green);display:inline-block}
  .dot.wait{background:#d99100}
  .dot.off{background:#98a2b3}
  .open{font-size:12.5px;color:var(--blue);text-decoration:none;background:var(--blue-bg);
    padding:5px 13px;border-radius:8px;white-space:nowrap}
  .open:hover{background:#d3e2fb}
  .open.disabled{color:var(--ink3);background:var(--gray-bg)}
  .acts{display:flex;align-items:center;gap:6px}
  .open.alt{background:var(--gray-bg);color:var(--ink2)}
  .open.alt:hover{background:#e3e7ee}
  .srv-ip{margin:8px 0 2px;font-size:13px;color:var(--ink2);font-family:ui-monospace,Consolas,monospace}
  .srv-spec,.srv-role{margin:0;color:var(--ink3);font-size:12.5px}
  .repos{display:grid;grid-template-columns:1fr 1fr;gap:14px}
  .repo-box{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:8px 16px 12px}
  .repo-box h4{margin:10px 0 6px;font-size:13px;color:var(--ink3);font-weight:600;
    display:flex;justify-content:space-between}
  .repo-box h4 span{font-weight:400;color:#98a2b3}
  ul.repo-list{list-style:none;margin:0;padding:0}
  ul.repo-list li{display:flex;align-items:center;justify-content:space-between;
    gap:10px;padding:7px 0;border-bottom:1px dashed #eef1f6}
  ul.repo-list li:last-child{border-bottom:0}
  ul.repo-list a{text-decoration:none;color:var(--ink);display:flex;flex-direction:column;min-width:0}
  ul.repo-list a b{font-size:13px;font-weight:600}
  ul.repo-list a span{font-size:12px;color:var(--ink3);overflow:hidden;
    text-overflow:ellipsis;white-space:nowrap;max-width:300px}
  ul.repo-list a:hover b{color:var(--blue)}
  .vis{font-style:normal;font-size:11.5px;padding:2px 8px;border-radius:999px;white-space:nowrap}
  .vis.priv{background:var(--gray-bg);color:var(--ink3)}
  .vis.pub{background:var(--amber-bg);color:var(--amber)}
  .repo-note{margin:12px 0 2px;padding-top:12px;border-top:1px dashed #eef1f6;
    font-size:12.5px;color:var(--ink3)}
  .repo-note a{color:var(--blue);text-decoration:none}
  .repo-note a:hover{text-decoration:underline}
  details.archive{margin-top:34px;background:var(--card);border:1px solid var(--line);
    border-radius:12px;padding:0 16px}
  details.archive summary{cursor:pointer;padding:14px 0;font-size:13.5px;color:var(--ink2);font-weight:600}
  details.archive ul{list-style:none;margin:0;padding:0 0 12px}
  details.archive li{display:flex;gap:12px;padding:6px 0;font-size:12.5px;color:var(--ink3);
    border-top:1px dashed #eef1f6}
  details.archive li b{color:var(--ink2);font-weight:600;min-width:210px}
  footer{margin-top:28px;color:#8b95a4;font-size:12px;line-height:1.8}
  footer code{background:#e7ebf2;border-radius:5px;padding:1px 6px;color:var(--ink2)}
  @media(max-width:760px){
    .repos{grid-template-columns:1fr}
    .wrap{padding:22px 14px 40px}
    ul.repo-list a span{max-width:200px}
  }
"""


def main():
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    services = "\n".join(service_card(s) for s in SERVICES)
    servers = "\n".join(server_card(s) for s in SERVERS)
    archived = "\n".join(archived_row(t, n) for t, n in ARCHIVED)

    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="color-scheme" content="light">
<title>同步看板 · Sync Dashboard</title>
<style>%(css)s</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <h1>同步看板</h1>
    <p class="sub">服务器 · 站点 · 代码仓库 · 最后检查 %(now)s</p>
    <div class="stats">
      <span class="stat"><b>%(on)d</b>在线服务</span>
      <span class="stat"><b>%(hosts)d</b>台服务器</span>
      <span class="stat"><b>%(repos)d</b>个仓库</span>
      <span class="stat"><b>%(check)d</b>项待确认</span>
    </div>
  </header>

  <h2>在线服务</h2>
  <div class="grid">
%(services)s
  </div>

  <h2>服务器</h2>
  <div class="grid">
%(servers)s
  </div>

  <h2>代码仓库</h2>
  <div class="repos">
    <div class="repo-box">
      <h4>GitCode<span>%(gc)d 个 · 全部私有</span></h4>
      <ul class="repo-list">
%(gc_rows)s
      </ul>
    </div>
    <div class="repo-box">
      <h4>GitHub<span>%(gh)d 个</span></h4>
      <ul class="repo-list">
%(gh_rows)s
      </ul>
      <p class="repo-note">Pages 站点：
        <a href="https://wangxsboss.github.io/sync-dashboard/" target="_blank" rel="noopener">
          wangxsboss.github.io/sync-dashboard</a></p>
    </div>
  </div>

  <details class="archive">
    <summary>已下线 / 已过期（%(arch)d 项）</summary>
    <ul>
%(archived)s
    </ul>
  </details>

  <footer>
    本页面为静态公开页，<b>不含任何账号、口令或 token</b>。凭据保存在本机
    <code>D:\\AccountVault\\</code>，不入库、不上传。<br>
    2026-12-03 已移除历史版本中内嵌的全部凭据并重写提交历史；如发现异常入口请以本页为准。
  </footer>
</div>
</body>
</html>
""" % {
        "css": CSS,
        "now": now,
        "on": STATS["on"],
        "check": STATS["check"],
        "hosts": STATS["hosts"],
        "repos": STATS["repos"],
        "services": services,
        "servers": servers,
        "gc": len(REPOS_GITCODE),
        "gh": len(REPOS_GITHUB),
        "gc_rows": repo_list(REPOS_GITCODE, "gitcode"),
        "gh_rows": repo_list(REPOS_GITHUB, "github"),
        "arch": len(ARCHIVED),
        "archived": archived,
    }

    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("written %s (%d bytes)" % (OUT, len(html.encode("utf-8"))))


if __name__ == "__main__":
    main()
