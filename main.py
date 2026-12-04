#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — entry program.

Writes one short story (1-1000 characters, UTF-8) to /output/entry.txt.
The story is embedded below and verified against a pinned SHA-256 and an
exact byte count before anything is written, so a changed story fails
loudly instead of silently submitting the wrong text.

Run locally with OUTPUT_DIR set to a scratch directory; the grader runs
it in a sandbox where /output is mounted.
"""

import hashlib
import os
import sys

STORY = (
    "Setiap pagi sebelum sekolah, Dimas naik ke atap membawa selusin toples kaca. "
    "Ia menangkap suara hujan di atas seng, lonceng tukang es krim, azan dari masjid "
    "ujung jalan, dan tawa Nenek. Nenek tuli sejak kecil; seumur hidup ia tak pernah "
    "mendengar tawanya sendiri. 'Buat apa?' tanya tetangga. 'Supaya Nenek bisa "
    "mendengar kota,' kata Dimas.\n"
    "\n"
    "Di ulang tahun Nenek yang ketujuh puluh, Dimas membuka toplesnya satu per satu "
    "di kamar yang sunyi. Hujan. Lonceng. Azan. Nenek tidak mendengar apa-apa, tapi "
    "ia tersenyum setiap kali.\n"
    "\n"
    "Toples terakhir berlabel 'Suara Nenek'. Dimas membukanya. Nenek mengerjap — "
    "lalu tertawa, keras dan panjang, karena untuk pertama kalinya seumur hidup, ia "
    "mendengar tawanya sendiri. Dimas ikut tertawa sambil menangis.\n"
    "\n"
    "Kota itu akhirnya masuk. Bukan lewat telinga, melainkan lewat tawa yang pulang "
    "ke pemiliknya."
)

# Pinned by the build: filled in after the story text is final.
EXPECTED_SHA256 = "f43ad186321e783f9730dda89841b712a6024443f282f7abe55989f1bd011d68"
EXPECTED_BYTES = 840


def main() -> int:
    data = STORY.encode("utf-8")
    if not 1 <= len(STORY) <= 1000:
        print(f"gate fail: story is {len(STORY)} characters, need 1..1000",
              file=sys.stderr)
        return 1
    if STORY != STORY.strip():
        print("gate fail: story has leading/trailing whitespace", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256 or len(data) != EXPECTED_BYTES:
        print(f"gate fail: story hash/bytes mismatch: sha256={digest} "
              f"bytes={len(data)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path}: {len(STORY)} chars, {len(data)} bytes, "
          f"sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
