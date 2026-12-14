#!/usr/bin/env python3
"""
Remove acentos e diacríticos de todos os VALORES dos arquivos pt_br.json do Resource Pack
(normalização Unicode NFD descartando marcas de categoria 'Mn': ç->c, ã->a, é->e, etc.).

Motivo: a interface customizada do Clover Kingdom: Rebirth desenha texto com fontes
bitmap só ASCII, então caracteres acentuados aparecem como '?'.

- Chaves JSON não são alteradas.
- Placeholders (%s, %d, %1$s, %%, {key.*}) e códigos de cor (§/&) são ASCII e não mudam.
- A ordem das chaves é preservada; saída em UTF-8 sem BOM, LF, indentação de 2 espaços.
"""

from __future__ import annotations

import json
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PACK_DIR = ROOT / "CloverKingdomRebirth-PTBR"

# Caracteres sem decomposição NFD que ainda precisam virar ASCII
EXTRA_MAP = {
    "º": "o",
    "ª": "a",
}


def strip_diacritics(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    stripped = unicodedata.normalize("NFC", stripped)
    return "".join(EXTRA_MAP.get(ch, ch) for ch in stripped)


def main() -> int:
    files = sorted(PACK_DIR.glob("assets/*/lang/pt_br.json"))
    if not files:
        print(f"Nenhum pt_br.json encontrado em {PACK_DIR}")
        return 1

    total_changed = 0
    leftover = Counter()
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        changed = 0
        out = {}
        for key, value in data.items():
            if isinstance(value, str):
                new_value = strip_diacritics(value)
                if new_value != value:
                    changed += 1
                leftover.update(ch for ch in new_value if ord(ch) > 127)
                out[key] = new_value
            else:
                out[key] = value
        with path.open("w", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
            f.write("\n")
        total_changed += changed
        print(f"  {path.relative_to(ROOT).as_posix()}: {len(out)} chaves, {changed} valores alterados")

    print(f"\nTotal de valores alterados: {total_changed}")
    print(f"Caracteres nao-ASCII restantes (pontuacao tipografica, ja presente no original em ingles): {dict(leftover)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
