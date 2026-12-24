# Three Stamps, Two Signatures, Zero Packets

[![make.fun · u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/tqn-99/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/rank.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/tqn-99/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/reward.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

Entry teks untuk kompetisi make.fun "One Word for Your Wi-Fi Speed Right
Now": satu kata tak terlupakan untuk kecepatan Wi-Fi saat ini, didukung
catatan punchy maksimal delapan kata, total maksimal 180 karakter.

Kata vonisnya **Bureaucracy** — setiap paket data diperlakukan seperti
berkas yang butuh tiga stempel dan dua tanda tangan sebelum boleh bergerak.

## Cara run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Program menulis `entry.txt` ke `MAKEFUN_OUTPUT_DIR` (default `/output`),
mencetak entry yang sama ke stdout, dan memvalidasi batas total 180
karakter, catatan 100 karakter, dan catatan maksimal 8 kata dengan assert.
Tanpa dependensi di luar pustaka standar Python 3.
