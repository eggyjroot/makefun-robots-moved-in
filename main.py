"""Robots Moved In - pick ungguli-6/7 S7-01 (121 byte).

Mekanisme tunggal: captcha adalah surat suara pemilu rumah.
- Gagal 2 lampu lalu lintas = suara manusia ditolak ("ballot rejected") -
  adegan gagal relatable Z1 dipertahankan di kalimat pertama.
- Vacuum lulus dalam 1 detik = suara robot terhitung.
- Forensik: kulkas mencatat hasil resmi "Logged 4-1" (kode top sensus:
  catatan forensik 7/11 tetangga R1, 3,1x pengayaan vs field).
- Konsekuensi keras bernama: "locks changed" - manusia kehilangan akses.
- Punchline kata terakhir = status: "Minority."

Satu mekanisme, lima klausa pendek satu-glance, digit konkret (2, 1, 4-1).
Duel sintesis ungguli-7 (4 AI + 4 pembaca buta + micro): S7-01 mengalahkan
Z1 di kedua juri (AI 97,5 vs 96,5; pembaca 79,0 vs 77,5; pairwise 7-1;
micro 3-1) dan X1 terhitung (AI +13,5 / pembaca +16,0).

Output: menulis ENTRY ke /output/entry.txt TANPA newline ekor, sehingga
panjang output mentah harness = panjang entry persis (121 <= 240).
"""

ENTRY = "My fridge failed me on 2 traffic lights: ballot rejected. Vacuum passed in 1 second. Logged 4-1, locks changed. Minority."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
