#!/usr/bin/env python3
"""Cari video ID + title YouTube per query via headless browser (DOM approach)."""
import subprocess, time, sys, json, urllib.parse

def search(query, n=4):
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
    subprocess.run(["agent-browser","close"], capture_output=True)
    subprocess.run(["agent-browser","open",url], capture_output=True)
    time.sleep(5)
    js = r"""
      (() => {
        const out = [];
        const blocks = document.querySelectorAll('ytd-video-renderer, ytd-rich-item-renderer, div#dismissible');
        blocks.forEach(b => {
          const link = b.querySelector('a[href*="watch?v="]');
          if(!link) return;
          const m = (link.getAttribute('href')||'').match(/v=([A-Za-z0-9_-]{11})/);
          if(!m) return;
          let title = '';
          const ts = b.querySelector('yt-formatted-string[title], h3 yt-formatted-string, #video-title');
          if(ts) title = (ts.getAttribute('title') || ts.textContent || '').trim();
          if(!title) title = (link.getAttribute('aria-label') || '').trim().slice(0,120);
          if(title) out.push({id: m[1], title: title.slice(0,100)});
        });
        const seen=new Set(),res=[];
        out.forEach(x=>{if(!seen.has(x.id)){seen.add(x.id);res.push(x);}});
        return JSON.stringify(res.slice(0,8));
      })();
    """
    out = subprocess.run(["agent-browser","eval",js], capture_output=True, text=True)
    subprocess.run(["agent-browser","close"], capture_output=True)
    try:
        raw = out.stdout.strip()
        if raw.startswith('"') and raw.endswith('"'):
            raw = json.loads(raw)
        return json.loads(raw)
    except Exception as e:
        print("ERR parse:", e, out.stdout[:200], file=sys.stderr)
        return []

if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "Matematika kelas 4 pecahan"
    print(f"# {q}")
    res = search(q)
    for r in res[:4]:
        print(f"{r['id']} | {r['title']}")
