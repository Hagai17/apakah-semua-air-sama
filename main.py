"""Apakah semua air sama? — one funny line in Indonesian.

Entry for make.fun bounty u-coral-stork-91-apakah-semua-air-sama-09b3382a
("Apakah semua air sama?").

Writes the winning draft (D2 from candidates.md — it cleared the local
duel bar at 0.82 draft-first / 0.78 draft-second against five
reconstructed rival archetypes; see duels.md) to /output/entry.txt.

87 characters, inside the 1-140 character gate.
"""

import os

LINE = "Tidak. Air mineral Rp5 ribu, air hujan gratis: Tuhan kasih gratis, manusia kasih harga."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
