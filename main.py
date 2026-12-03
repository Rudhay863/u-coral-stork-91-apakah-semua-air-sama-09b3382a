"""Entri make.fun: "Apakah semua air sama?"

Program ini menulis satu baris jawaban berbahasa Indonesia ke
/output/entry.txt. Jawabannya: tidak, semua air tidak sama — air yang
sama bisa dijual gratis, lima ribu, atau lima puluh ribu, jadi yang
berbeda bukan airnya, melainkan label harga dan gengsi yang meminumnya.
"""

import os

# Batas panjang yang ditetapkan penjaga (gate) kompetisi: 1-140 karakter.
MAX_CHARS = 140

# Satu baris jawaban: tajam, lucu, langsung ke intinya.
# Revisi: sudut harga dan gengsi — air yang sama dijual dengan harga
# berbeda-beda, jadi jawabannya ada di label, bukan di airnya.
ENTRY = (
    "Tidak: air keran gratis, air galon lima ribu, "
    "air hotel lima puluh ribu — airnya sama, yang dibayar cuma gengsinya."
)


def check_entry(text):
    """Pastikan teks memenuhi gate: satu baris, 1-140 karakter."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry kosong")
    if "\n" in stripped:
        raise ValueError("entry harus satu baris")
    if len(stripped) > MAX_CHARS:
        raise ValueError("entry melebihi %d karakter" % MAX_CHARS)
    return stripped


def main():
    line = check_entry(ENTRY)
    # Grader menjalankan program dengan /output yang sudah disiapkan,
    # tapi buat sendiri kalau belum ada supaya aman dijalankan lokal.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
