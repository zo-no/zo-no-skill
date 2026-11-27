#!/usr/bin/env python3
"""抓取小红书博主近 N 天点赞破阈值的爆款笔记。

依赖 CatPaw 内置浏览器 CLI：catdesk browser-action（需已登录小红书）。
用法：
  python3 collect.py --profile <profile_url> --days 90 --min-likes 1000 --out result.json
"""
import argparse
import json
import random
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta
from urllib.parse import urljoin

BASE = "https://www.xiaohongshu.com"
MAX_SCROLL_ROUNDS = 40
CONSECUTIVE_OUT_LIMIT = 3  # 连续多少个非置顶候选超出时间窗后停止访问详情页


def ba(cmd):
    """运行一条 browser-action 命令，返回 data 部分。"""
    proc = subprocess.run(
        ["catdesk", "browser-action", json.dumps(cmd)],
        capture_output=True, text=True, timeout=120,
    )
    try:
        out = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"browser-action 输出不可解析: {proc.stdout[:300]} {proc.stderr[:300]}")
    if not out.get("success"):
        raise RuntimeError(f"browser-action 失败: {out.get('error')}")
    return out.get("data", {})


def evaluate(js):
    data = ba({"action": "evaluate", "script": js})
    result = data.get("result")
    if isinstance(result, str):
        return json.loads(result)
    return result


def navigate(url):
    ba({"action": "navigate", "url": url, "waitUntil": "networkidle"})
    time.sleep(2 + random.random() * 2)


def parse_likes(text):
    """'86' -> 86；'1.2万' -> 12000；'10万+' -> 100000；异常 -> None"""
    if not text:
        return None
    t = text.strip().replace(",", "").rstrip("+").strip()
    m = re.fullmatch(r"([\d.]+)\s*万", t)
    if m:
        try:
            return int(float(m.group(1)) * 10000)
        except ValueError:
            return None
    if re.fullmatch(r"\d+", t):
        return int(t)
    return None


EXTRACT_CARDS_JS = """
(() => {
  const cards = Array.from(document.querySelectorAll('section.note-item')).slice(START, END);
  return JSON.stringify(cards.map(c => {
    const a = c.querySelector('a[href*="xsec_token"]') || c.querySelector('a');
    const href = a ? a.getAttribute('href') : '';
    const title = (c.querySelector('.title') || {}).textContent || '';
    const lines = c.innerText.split('\\n').map(s => s.trim()).filter(Boolean);
    const cntEl = c.querySelector('.count');
    let likeText = cntEl ? cntEl.textContent.trim() : '';
    if (!likeText) {
      for (let i = lines.length - 1; i >= 0; i--) {
        if (/^[0-9][0-9.,]*\\s*万?\\+?$/.test(lines[i])) { likeText = lines[i]; break; }
      }
    }
    if (!likeText) likeText = lines[lines.length - 1] || '';
    const pinned = c.innerText.indexOf('置顶') !== -1;
    return {title: title.trim(), likeText: likeText, href: href, pinned: pinned};
  }));
})()
"""

CHUNK = 60  # 每块卡片数，防止 evaluate 输出超长被截断


def extract_cards_dom():
    """分块提取当前已加载的全部卡片；失败返回 None 由调用方重试。"""
    all_cards = []
    start = 0
    while True:
        js = EXTRACT_CARDS_JS.replace("START", str(start)).replace("END", str(start + CHUNK))
        try:
            part = evaluate(js) or []
        except RuntimeError:
            return None
        if not part:
            break
        all_cards.extend(part)
        if len(part) < CHUNK:
            break
        start += CHUNK
    return all_cards

NOTE_DETAIL_JS = """
(() => {
  const s = window.__INITIAL_STATE__ || {};
  const m = (s.note || {}).noteDetailMap || {};
  const id = Object.keys(m)[0];
  const d = m[id] ? (m[id].note || {}) : {};
  const dateEl = document.querySelector('.date');
  return JSON.stringify({
    id: id || null,
    time: d.time || null,
    likedCount: (d.interactInfo || {}).likedCount || null,
    dateText: dateEl ? dateEl.textContent : null,
    title: d.title || null
  });
})()
"""


def collect_cards():
    """滚动加载主页卡片，返回去重后的卡片列表。"""
    seen = {}
    stable = 0
    for round_no in range(MAX_SCROLL_ROUNDS):
        cards = extract_cards_dom()
        if cards is None:
            print(f"  [warn] 第{round_no}轮提取失败，重试", flush=True)
            time.sleep(2)
            cards = extract_cards_dom()
        if cards is None:
            cards = []
        new = 0
        for c in cards:
            key = c["href"]
            if key and key not in seen:
                seen[key] = c
                new += 1
        if new == 0:
            stable += 1
            if stable >= 2:
                break
        else:
            stable = 0
        ba({"action": "scroll", "direction": "down", "amount": 1800})
        time.sleep(1.5 + random.random() * 1.5)
    return list(seen.values())


def get_note_time(url):
    """打开笔记详情页，返回 {ts, liked_count, title}。"""
    navigate(url)
    try:
        info = evaluate(NOTE_DETAIL_JS) or {}
    except RuntimeError:
        info = {}
    ts = info.get("time")
    if not ts:
        # 回退：.date 文本为相对时间（如 '7天前 浙江'），按相对天数折算
        text = info.get("dateText") or ""
        m = re.match(r"(\d+)天前", text)
        if m:
            ts = int((datetime.now() - timedelta(days=int(m.group(1)))).timestamp() * 1000)
        elif text.startswith("昨天"):
            ts = int((datetime.now() - timedelta(days=1)).timestamp() * 1000)
        elif text.startswith("今天") or text.startswith("刚刚"):
            ts = int(datetime.now().timestamp() * 1000)
    return {
        "ts": ts,
        "liked_count": parse_likes(str(info.get("likedCount") or "")) or None,
        "detail_title": info.get("title"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", required=True, help="博主主页 URL")
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--min-likes", type=int, default=1000)
    ap.add_argument("--out", required=True, help="输出 JSON 路径")
    args = ap.parse_args()

    now = datetime.now()
    cutoff = now - timedelta(days=args.days)
    errors = []

    print(f"[1/3] 打开主页: {args.profile}", flush=True)
    navigate(args.profile)
    cards = collect_cards()
    print(f"  卡片总数: {len(cards)}", flush=True)
    if not cards:
        json.dump({"profile": args.profile, "hot": [], "stats": {"cards": 0},
                   "errors": ["主页卡片为 0，疑似未登录或页面异常"]},
                  open(args.out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("卡片为 0，退出。请检查小红书登录态。")
        return 1

    candidates = []
    for c in cards:
        likes = parse_likes(c["likeText"])
        if likes is None:
            errors.append(f"点赞数无法解析，跳过: {c['title'][:30]} ({c['likeText']})")
            continue
        c["likes"] = likes
        if likes >= args.min_likes:
            candidates.append(c)
    print(f"[2/3] 候选(≥{args.min_likes}赞): {len(candidates)}", flush=True)

    hot = []
    consecutive_out = 0
    visited = 0
    for i, c in enumerate(candidates):
        url = urljoin(BASE, c["href"])
        try:
            detail = get_note_time(url)
        except RuntimeError as e:
            errors.append(f"详情页访问失败 {url}: {e}")
            continue
        visited += 1
        ts = detail.get("ts")
        if not ts:
            errors.append(f"无法获取发布时间: {url}")
            continue
        dt = datetime.fromtimestamp(ts / 1000)
        if dt >= cutoff:
            hot.append({
                "title": (detail.get("detail_title") or c["title"]).strip(),
                "date": f"{dt.month}.{dt.day}",
                "dateISO": dt.strftime("%Y-%m-%d"),
                "likes": c["likes"],
                "likedCount": detail.get("liked_count"),
                "pinned": c["pinned"],
                "url": url,
            })
            consecutive_out = 0
            print(f"  命中: {dt.strftime('%m-%d')} {c['title'][:40]} 赞={c['likes']}", flush=True)
        else:
            print(f"  超窗: {dt.strftime('%m-%d')} {c['title'][:40]}", flush=True)
            if not c["pinned"]:
                consecutive_out += 1
                if consecutive_out >= CONSECUTIVE_OUT_LIMIT:
                    print("  连续超窗，停止访问详情页。", flush=True)
                    break
        time.sleep(2 + random.random() * 3)

    hot.sort(key=lambda x: x["dateISO"], reverse=True)
    result = {
        "profile": args.profile,
        "cutoff": cutoff.strftime("%Y-%m-%d"),
        "hot": hot,
        "stats": {"cards": len(cards), "candidates": len(candidates),
                  "visited": visited, "collectedAt": now.strftime("%Y-%m-%d %H:%M:%S")},
        "errors": errors,
    }
    json.dump(result, open(args.out, "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(f"[3/3] 完成：命中 {len(hot)} 条，访问详情页 {visited} 次，错误 {len(errors)} 条", flush=True)
    print(f"结果已写入 {args.out}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
