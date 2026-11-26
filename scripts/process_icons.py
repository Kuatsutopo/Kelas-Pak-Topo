#!/usr/bin/env python3
"""Proses 8 ikon 3D: hapus latar putih jadi transparan + resize ke 256x256.
Pakai fuzzy threshold (putih mendekati putih -> alpha 0) agar ikon muncul
bersih di latar portal gading (bukan kotak putih).
"""
from PIL import Image
import os

SRC = "/home/z/my-project/github_repo/public/icons/tmp"
DST = "/home/z/my-project/github_repo/public/icons"

keys = ["matematika","b_indonesia","b_inggris","ipas","pancasila","b_jawa","seni_rupa","b_banyumas"]

for k in keys:
    src = f"{SRC}/{k}.png"
    dst = f"{DST}/{k}.png"
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    print(f"{k}: sumber {w}x{h}")
    
    # Hapus latar putih: piksel yang mendekati putih (R,G,B > 235) -> alpha 0
    # Tapi pertahankan objek 3D yang punya highlight putih (R,G,B tinggi TAPI dekat dgn piksel non-putih)
    # Strategi: flood-fill dari tepi untuk hapus bg putih saja (bukan highlight objek)
    px = im.load()
    visited = [[False]*w for _ in range(h)]
    from collections import deque
    q = deque()
    # seed dari 4 tepi
    for x in range(w):
        q.append((0,x)); q.append((h-1,x))
    for y in range(h):
        q.append((y,0)); q.append((y,w-1))
    def is_white(r,g,b,a):
        return a > 0 and r > 235 and g > 235 and b > 235
    while q:
        y,x = q.popleft()
        if y<0 or y>=h or x<0 or x>=w or visited[y][x]: continue
        visited[y][x] = True
        r,g,b,a = px[x,y]
        if not is_white(r,g,b,a): continue
        px[x,y] = (r,g,b,0)  # transparan
        for dy,dx in ((-1,0),(1,0),(0,-1),(0,1)):
            q.append((y+dy,x+dx))
    
    # Resize ke 256x256 dengan LANCZOS
    im = im.resize((256,256), Image.LANCZOS)
    im.save(dst, "PNG", optimize=True)
    # hitung rasio non-transparan
    alpha = im.split()[-1]
    hist = alpha.histogram()
    non_trans = sum(hist[1:])
    total = sum(hist)
    print(f"  -> {dst} {im.size} | transparan {hist[0]/total*100:.1f}% | objek {non_trans/total*100:.1f}%")

print("\nSelesai.")
