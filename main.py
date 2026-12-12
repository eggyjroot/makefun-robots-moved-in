"""Robots Moved In - remedial final B1 printer (130 char).

Diagnosis S7-01 jatuh #1.705/3.894 di R2: gaya telegram 4 fragmen
meruntuhkan keterbacaan, CAPTCHA/ballot abstrak, tanpa saksi bernama,
punchline kriptik. B1 kembali ke satu adegan berkesinambungan terbaca
baca pertama: printer menyetujui surat resign yang belum ditandatangani,
mengemail saksi bernama+peran (Priya in HR), dan dalam satu menit badge
hanya membuka supply closet - status reversal konkret sebagai punchline.
Duel remedial final: AI 92 / pembaca 91, +3,0 vs X1 (#23 R1), jauh di
atas S7-01; unggul byte/tie-break (130 vs 185 A1).

Output: menulis ENTRY ke /output/entry.txt TANPA newline ekor, sehingga
panjang output mentah harness = panjang entry persis (130 <= 240).

Revisi eksekutor final (2026-12-12): teks B1 tidak berubah; bundle
transcript dilengkapi sesi remedial + executor dan usage rows sebelum
submit final, menggantikan S7-01 sebagai entry terhitung.
"""

ENTRY = "At 8:12 a.m. my printer approved my unsigned resignation, emailed Priya in HR, and by 8:13 my badge opened only the supply closet."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
