# Chess Calculator

Kalkulator catur berbasis web, dibuat untuk layar HP.

## Fitur
- Analisis posisi dengan Stockfish: bar centipawn, panah dan notasi best move
- Input FEN atau PGN, dengan review seluruh langkah
- Penilaian langkah (Best sampai Blunder) dan akurasi tiap pemain
- Human Move dengan Maia-3, rating 600–2600
- Flip board dan pilihan promosi

## Menjalankan
Semuanya jalan di browser, tanpa backend. Untuk lokal:

    python3 -m http.server

lalu buka http://localhost:8000

## Lisensi
Lihat `LICENSE` (AGPL-3.0).
- [Stockfish.js](https://github.com/nmrugg/stockfish.js): GPL-3.0
- [Maia-3](https://github.com/CSSLab/maia3) (bobot model): AGPL-3.0
- [maia3-js](https://www.npmjs.com/package/maia3-js), ONNX Runtime Web: MIT
- [chess.js](https://github.com/jhlywa/chess.js): BSD-2-Clause
