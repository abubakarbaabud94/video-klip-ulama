"""Ambil caption per platform dari CAPTION.md tiap proyek klip.ulama -> captions.json"""
import json, re, sys, glob, os
P = r"C:/Users/abuba/Downloads/Aplikasi/Video-Kit-Mac/Video-Kit-Mac/projects"
SINGLE = {
    11: ("Tidur Pun Bisa Jadi Ibadah",
         "Malam ini tidurmu mau diniati apa? 1 istirahat biar kuat ibadah · 2 biar jauh dari maksiat. Tulis angkanya 👇"),
    13: ("Batagor Masih Ngebul? Tunggu Dulu",
         "Kalau makanan masih ngebul, kamu tim mana? 1 langsung sikat · 2 sabar tunggu agak hangat. Tulis angkanya 👇"),
}
ORDER = [3, 15, 4, 19, 9, 18, 12, 16, 7, 20, 10, 17, 5, 21, 11, 6, 13, 14, 8]


def folder(n):
    c = [d for d in glob.glob(f"{P}/2026-12_ku-{n:02d}-*") if glob.glob(d + "/output/FINAL_*.mp4")]
    return c[0]


def sections(md):
    out = {}
    for part in re.split(r"^## +", md, flags=re.M)[1:]:
        head, _, body = part.partition("\n")
        out[head.strip().lower()] = body
    return out


def blocks(body):
    return [b.strip("\n") for b in re.findall(r"```[a-z]*\n(.*?)```", body, flags=re.S)]


def judul(body):
    m = re.search(r"Judul[^\n`]*?[:\s]\s*(?:`([^`\n]+)`|\*\*([^*\n]+)\*\*)", body)
    return (m.group(1) or m.group(2)).strip() if m else None


def find(sec, *keys):
    for k, v in sec.items():
        if any(x in k for x in keys):
            return v
    return None


res = []
for day, n in enumerate(ORDER):
    d = folder(n)
    md = open(d + "/CAPTION.md", encoding="utf-8").read()
    slug = re.sub(r"^2026-12_ku-\d+-|_(codex|deepseek|claude)$", "", os.path.basename(d))
    if n in SINGLE:  # caption tunggal (tanpa bagian per platform)
        t, q = SINGLE[n]
        body = md.split("\n", 1)[1].split("(TikTok tambah")[0].strip()
        body = re.sub(r"\n\s*Judul alternatif:.*", "", body).strip()
        tag_tt = re.sub(r"(#klipulama)", r"\1 #fyp", body)
        res.append(dict(no=n, day=day, folder=os.path.basename(d), file=f"ku-{n:02d}-{slug}.mp4",
                        tiktok=tag_tt, ig=body + "\n\nFollow @klip.ulama untuk klip kajian berikutnya.",
                        yt_title=f"{t} | KH. Aniq Muhammad Makky #Shorts", yt_desc=body,
                        fb_title=f"{t} | KH. Aniq Muhammad Makky",
                        fb_desc=body + "\n\nFollow Klip Ulama untuk klip kajian berikutnya.", first=q))
        continue
    sec = sections(md)
    tt, ig, yt, fb, kom = (find(sec, "tiktok"), find(sec, "instagram"), find(sec, "youtube"),
                           find(sec, "facebook"), find(sec, "komentar"))
    ytb = blocks(yt)
    ytt = judul(yt)
    if ytt is None:  # judul di blok pertama
        ytt, ytb = ytb[0], ytb[1:]
    fbb = blocks(fb)
    fbt = judul(fb) or ytt.replace(" #Shorts", "")
    r = dict(no=n, day=day, folder=os.path.basename(d), file=f"ku-{n:02d}-{slug}.mp4",
             tiktok=blocks(tt)[0], ig=blocks(ig)[0], yt_title=ytt.strip("` "), yt_desc=ytb[0],
             fb_title=fbt.strip("` "), fb_desc=fbb[-1], first=blocks(kom)[0] if kom else "")
    res.append(r)

sys.stdout.write(json.dumps(res, ensure_ascii=False, indent=1)); sys.exit()
for r in res:
    print(r["day"], r["no"], r["file"], "| YT:", r["yt_title"], "| FB:", r["fb_title"],
          "| len tt/ig/first:", len(r["tiktok"]), len(r["ig"]), len(r["first"]),
          "| ytlen", len(r["yt_title"]))
