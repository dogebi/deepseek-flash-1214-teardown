#!/usr/bin/env python3
"""VTT(자동 자막) → transcript.js (문단 단위, 원문 한국어)."""
import pathlib, re, json, sys

def cues_from_vtt(path):
    raw = pathlib.Path(path).read_text(encoding="utf-8")
    out = []
    for b in raw.split("\n\n"):
        ls = [l for l in b.strip().split("\n") if l.strip()]
        if not ls or "-->" not in ls[0]:
            continue
        body = ls[1:]
        if not body:
            continue
        # 유튜브 자동 자막: 마지막 줄이 새로 추가된 구간
        last = re.sub(r"<[^>]+>", "", body[-1]).strip()
        last = re.sub(r"\s+", " ", last)
        if last and (not out or out[-1] != last):
            out.append(last)
    # 중복(직전 문장에 이미 포함된 접미 구간) 제거
    merged = []
    for c in out:
        if not merged:
            merged.append(c); continue
        prev = merged[-1]
        if c in prev:
            continue
        if prev.endswith(c):
            continue
        # 중첩 접두부 제거
        ov = 0
        for k in range(min(len(prev), len(c), 80), 4, -1):
            if prev.endswith(c[:k]):
                ov = k; break
        if ov:
            merged[-1] = prev + " " + c[ov:].lstrip()
        else:
            merged.append(c)
    return " ".join(merged)

def paragraphs(text, size=480):
    text = re.sub(r"\s+", " ", text).strip()
    sents = re.split(r"(?<=[.?!])\s+|(?<=다\.)\s+|(?<=요\.)\s+", text)
    paras, acc = [], ""
    for s in sents:
        if not s: continue
        acc = (acc + " " + s).strip()
        if len(acc) >= size and re.search(r"[.?!]\s*$", acc):
            paras.append(acc); acc = ""
    if acc:
        if paras and len(acc) < 120:
            paras[-1] += " " + acc
        else:
            paras.append(acc)
    return paras

def main():
    vtt, out = sys.argv[1], sys.argv[2]
    txt = cues_from_vtt(vtt)
    paras = paragraphs(txt)
    pathlib.Path(out).write_text(
        "window.TRANSCRIPT = " + json.dumps(paras, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print("transcript:", len(paras), "paras,", len(txt), "chars")

if __name__ == "__main__":
    main()
