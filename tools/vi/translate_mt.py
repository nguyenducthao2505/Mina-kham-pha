# Dich may tu dong giao dien GCompris sang tieng Viet (mo hinh VietAI/envit5-translation).
# Ket qua luu vao tools/vi/vi_mt.json ({cau goc tieng Anh: ban dich}).
# Chay lai nhieu lan duoc: cau da dich se duoc bo qua.
import json
import os
import re
import sys
import time

import polib
import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

sys.path.insert(0, os.path.dirname(__file__))
from make_vi_po import VI, DATA, COMMENT_DATA  # noqa: E402

SRC = "poqm/fr/gcompris_qt.po"
OUT = "tools/vi/vi_mt.json"
MODEL = "VietAI/envit5-translation"
MINUTES = float(os.environ.get("MT_MINUTES", "150"))
BATCH = 16

LETTERS = re.compile(r"[A-Za-z]{2,}")


def is_data(entry, text):
    com = (entry.comment or "") + " " + (entry.tcomment or "")
    if "|" in text or (";" in text and " " not in text):
        return True
    if re.search(r"(?i)separated by|list of|do not translate|don't translate", com):
        return True
    if not LETTERS.search(text):
        return True
    return False


def load():
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save(done):
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(done, f, ensure_ascii=False, indent=0, sort_keys=True)
    os.replace(tmp, OUT)


def collect(done):
    po = polib.pofile(SRC)
    todo = []
    for e in po:
        if e.obsolete or e.msgid in VI or e.msgid in DATA:
            continue
        if any(k in ((e.comment or "") + (e.tcomment or "")) for k in COMMENT_DATA):
            continue
        for text in (e.msgid, e.msgid_plural):
            if text and text not in done and not is_data(e, text) and text not in todo:
                todo.append(text)
    return todo


class Translator:
    def __init__(self):
        torch.set_num_threads(os.cpu_count() or 4)
        self.tok = AutoTokenizer.from_pretrained(MODEL)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(MODEL)
        self.model.eval()
        self.cache = {}

    def raw(self, texts):
        need = [t for t in dict.fromkeys(texts) if t not in self.cache]
        need.sort(key=len)
        for i in range(0, len(need), BATCH):
            chunk = need[i:i + BATCH]
            enc = self.tok(["en: " + t for t in chunk], return_tensors="pt", padding=True,
                           truncation=True, max_length=480)
            with torch.no_grad():
                out = self.model.generate(**enc, max_length=512, num_beams=2)
            for src, o in zip(chunk, self.tok.batch_decode(out, skip_special_tokens=True)):
                o = re.sub(r"^\s*vi\s*:\s*", "", o).strip()
                self.cache[src] = o
        return [self.cache[t] for t in texts]


def prepare(text):
    return text.replace("GCompris'", "Mina's").replace("GCompris", "Mina")


def finish(text):
    return re.sub(r"Mina(?! khám phá)('s)?", "Mina khám phá", text)


LINE_TOKEN_RE = re.compile(r"(<[^>]+>|%L?\d+|%n|&[a-zA-Z]+;|https?://\S+|\b[A-Z][a-z]*\+[A-Za-z0-9]+\b)")


def mask(line):
    """Thay cac the HTML, %1, phim tat... bang X1, X2... de dich ca cau cho tu nhien."""
    toks = []

    def rep(m):
        toks.append(m.group(0))
        return "X%d" % len(toks)
    return LINE_TOKEN_RE.sub(rep, line), toks


def unmask(out, toks):
    for i in range(len(toks), 0, -1):
        if len(re.findall(r"X%d(?!\d)" % i, out)) != 1:
            return None
    for i in range(len(toks), 0, -1):
        out = re.sub(r"X%d(?!\d)" % i, lambda m, t=toks[i - 1]: t, out)
    return out


def split_sentences(s):
    if len(s) < 350:
        return [s]
    return re.split(r"(?<=[.!?])\s+", s)


def segments(line):
    """Cach du phong: dich rieng tung doan chu nam giua cac the/so thu tu."""
    pieces = []
    for part in LINE_TOKEN_RE.split(line):
        if not part:
            continue
        if LINE_TOKEN_RE.fullmatch(part) or not LETTERS.search(part) or part.strip() == "Mina":
            pieces.append(("k", part))
            continue
        lead = part[: len(part) - len(part.lstrip())]
        trail = part[len(part.rstrip()):]
        if lead:
            pieces.append(("k", lead))
        sents = split_sentences(part.strip())
        for j, s in enumerate(sents):
            pieces.append(("t", s))
            if j < len(sents) - 1:
                pieces.append(("k", " "))
        if trail:
            pieces.append(("k", trail))
    return pieces


def translate_group(tr, texts):
    """Dich mot nhom cau goc, tra ve {goc: ban dich}."""
    lines = {}
    for t in texts:
        for line in prepare(t).split("\n"):
            if LETTERS.search(line) and line.strip() != "Mina":
                lines[line] = mask(line)
    long_lines = [l for l, (m, _) in lines.items() if len(m) >= 350]
    direct = [l for l in lines if l not in long_lines]
    outs = dict(zip(direct, tr.raw([lines[l][0] for l in direct]))) if direct else {}
    result, failed = {}, list(long_lines)
    for l in direct:
        u = unmask(outs[l], lines[l][1])
        if u is None or not u.strip():
            failed.append(l)
        else:
            result[l] = u
    plans = {l: segments(l) for l in failed}
    segs = [s for p in plans.values() for k, s in p if k == "t"]
    res = dict(zip(segs, tr.raw(segs))) if segs else {}
    for l, p in plans.items():
        result[l] = "".join(res[s] if k == "t" else s for k, s in p)
    final = {}
    for t in texts:
        out_lines = []
        for line in prepare(t).split("\n"):
            out_lines.append(result.get(line, line))
        final[t] = finish("\n".join(out_lines))
    return final


def main():
    start = time.time()
    done = load()
    todo = collect(done)
    print("Can dich:", len(todo), "cau; da co:", len(done))
    if not todo:
        report(0)
        return
    tr = Translator()
    step = 64
    for i in range(0, len(todo), step):
        group = todo[i:i + step]
        done.update(translate_group(tr, group))
        save(done)
        print("Da dich %d/%d (%.1f phut)" % (min(i + step, len(todo)), len(todo), (time.time() - start) / 60), flush=True)
        if time.time() - start > MINUTES * 60:
            break
    report(len(collect(done)))


def report(remaining):
    print("Con lai:", remaining, "cau")
    gh = os.environ.get("GITHUB_OUTPUT")
    if gh:
        with open(gh, "a") as f:
            f.write("remaining=%d\n" % remaining)


if __name__ == "__main__":
    main()
