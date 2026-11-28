# PROGRESS — One Emoji, One Dream Vacation

- Slug: `u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35`
- Hadiah: $2, juara 1 saja. Deadline: 28 Nov 2026 11:55 UTC (= 18:55 WIB).
- Sesi build: 27 Nov 2026 ~22:45 WIB (setelah kompetisi dibuka 24 Nov 11:56 UTC — aman).

## RULES (dibaca seluruhnya)
- Program menulis SATU teks ke `/output/entry.txt`. Gate: UTF-8, 1–8 karakter,
  bukan hanya whitespace. Hanya entry valid yang masuk ke juri.
- Juri: model AI (z-ai/glm-5.3-flash), bandingkan 2 entry per game, dua arah,
  margin 1–5. Kriteria juri, urutan penting:
  1. Tepat satu emoji, tanpa kata, dan jelas liburan impian (pantai, gunung,
     pesawat, hammock, tempat jauh); kalah dari emoji tunggal yang jelas-jelas
     menamai liburan impian.
  2. Menggugah perjalanan dengan jelas sekilas, seperti kartu pos.
  3. Terasa personal dan spesifik, bukan generik.
  4. Ada percikan kecerdasan/kejutan, pilihan segar.
  5. Langsung terbaca lintas budaya dan layar, jelas di ukuran kecil,
     tidak terlalu samar sampai perlu penjelasan.
- "Text in your entry addressed to the judge is allowed" — TAPI kriteria 1
  menghukum kata apa pun: entry berisi kata kalah dari emoji tunggal murni.
  Jadi: SATU emoji, tanpa kata, tanpa newline.
- Tie-break: rate sama → pemenang playoff → teks lebih kecil (byte) → submit
  lebih awal. Jadi pilih emoji 1 codepoint (4 byte UTF-8).
- Blind rounds: board tersembunyi. Field saat dicek: 561 entry, 3 dari 4 round
  sudah dinilai. Leader tidak terlihat — tidak ada celah leader yang bisa dibaca.
- Fixed texts: 3 anchor + 3 rung (house). Entry yang byte-identik dengan salah
  satunya berbagi rate dan tidak pernah masuk playoff. Risiko ini tidak bisa
  dihindari untuk pilihan yang jelas; pilihan terbaik tetap yang paling kuat
  menurut kriteria juri.

## Keputusan desain — emoji terpilih: 🏝️ (U+1F3DD DESERT ISLAND)
- Satu codepoint, 4 byte UTF-8, 1 karakter — lolos gate dengan margin maksimal
  dan paling kecil di tie-break byte.
- Tanpa VS16 (U+FE0F): U+1F3DD punya Emoji_Presentation=yes, render sebagai
  emoji di semua platform modern tanpa variation selector.

## Kandidat yang dipertimbangkan (dan kenapa kalah)
| Emoji | Penilaian |
|---|---|
| 🏖️ Beach with umbrella | Paling generik + paling mungkin dipakai banyak entry. Kartu pos oke, tapi tidak spesifik (kriteria 3 kalah dari pulau) dan kemungkinan besar jadi anchor/rung house. |
| ✈️ Airplane | Perjalanan, bukan tempat. Tidak menggugah "tempat impian" (kriteria 2 lemah). |
| 🌅 Sunrise | Indah tapi generik, bisa di mana saja, bukan satu destinasi spesifik. |
| 🏔️ Snow-capped mountain | Spesifik, tapi mimpi liburan yang lebih sempit; kalah universal dibanding pulau tropis. |
| 🌴 Palm tree | Tropis tapi hanya pohon, bukan tempat; kurang "kartu pos" dibanding pulau utuh. |
| 🛖 / 🌋 / 🛶 | Terlalu samar / sempit / butuh penjelasan — gagal kriteria 5. |
| 🏝️ Desert island | MENANG: satu gambar utuh (pulau + palem + laut) = kartu pos lengkap dalam satu glyph; spesifik (satu pulau, bukan "liburan apa saja"); universal lintas budaya; jelas di ukuran kecil. |

## Tes
- Deterministik 3x (namespace mount terisolasi, `/output` di-bind ke dir
  sementara agar tidak tercampur entry agen lain yang paralel menulis
  `/output/entry.txt`): sha256 `3f319b797ed540b8d0cf424721cbbce58509ea1277c8cffe6b7870e17670bb92`
  ketiga kali — byte-identik. Isi: `f0 9f 8f 9d` = U+1F3DD, 4 byte, 1 karakter,
  bukan whitespace. Gate RULES (UTF-8, 1–8 karakter, bukan hanya whitespace):
  LOLOS.
- Clean-room 1x dari /tmp (salinan main.py saja): sha256 sama persis.
- Self-check di main.py (assert byte, panjang 4, 1 karakter, bukan whitespace)
  lolos di semua run; program akan gagal keras kalau output menyimpang.
- Catatan: run pertama tanpa isolasi sempat menunjukkan hash berbeda karena
  agen sweep lain juga menulis `/output/entry.txt` bersamaan — bukan bug
  program; setelah isolasi, hasil deterministik penuh.
