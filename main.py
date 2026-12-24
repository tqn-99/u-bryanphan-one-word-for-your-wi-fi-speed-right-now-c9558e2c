"""One Word for Your Wi-Fi Speed Right Now — entry teks make.fun.

Satu kata vonis untuk kecepatan Wi-Fi saat ini, didukung catatan punchy
maksimal delapan kata. Kata yang dipilih adalah vonis sistem, bukan kata
sifat generik: setiap paket data diperlakukan seperti berkas yang harus
melewati loket stempel dan tanda tangan sebelum boleh bergerak.
"""

import os

WORD = "Bureaucracy"
NOTE = "Each packet needs three stamps, two signatures."
ENTRY = f"{WORD} — {NOTE}"


def main() -> None:
    assert len(ENTRY) <= 180, len(ENTRY)
    assert len(NOTE) <= 100, len(NOTE)
    assert len(NOTE.split()) <= 8, NOTE.split()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
# Tiga stempel, dua tanda tangan, nol paket yang lolos loket.
