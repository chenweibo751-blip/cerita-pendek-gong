#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI -- "Gong yang Didengar Hati".

A short story in Bahasa Indonesia (at most 1000 characters) about Laras, a
girl deaf since birth who repairs her village's cracked bronze gong and
"hears" it through the vibration in her chest. The program writes the
story, exactly as written below, to /output/entry.txt.

Verified locally: 765 characters, UTF-8, two runs byte-identical.
"""

import os

STORY = (
    "Di desa Kalijati, Laras yang tuli sejak lahir tak pernah mendengar gong besar di balai desa. "
    "Ia hanya merasakan getarannya di dada setiap festival panen.\n\n"
    "Suatu kemarau, gong itu retak. Para tetua berkata festival tahun ini batal. "
    "Laras menatap retakan itu semalaman, lalu mengangkat palu dan pahat peninggalan ayahnya.\n\n"
    "Tiga minggu ia bekerja: mengelas perunggu, menggosok permukaannya hingga mengilap seperti bulan purnama. "
    "Tangannya hafal setiap getaran.\n\n"
    "Malam festival, seluruh desa berkumpul. Laras mengangkat pemukul, menarik napas, lalu memukul gong itu.\n\n"
    "Bunyi bergema ke sawah, ke bukit, ke langit. Orang-orang menutup mata. "
    "Laras menempelkan telapak tangan ke perunggu yang masih bergetar dan tersenyum\u2014"
    "untuk pertama kalinya, ia mendengar dengan hatinya."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
