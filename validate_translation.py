#!/usr/bin/env python3
"""
Validador automatizado do Resource Pack PT-BR para Clover Kingdom: Rebirth (Minecraft 26.2 / NeoForge).

Verifica:
1. Sintaxe JSON, codificação UTF-8 sem BOM, quebras de linha LF e ausência de escapes \\uXXXX desnecessários.
2. Paridade estrita de chaves e ordem idêntica em todos os namespaces de lang (assets/*/lang/pt_br.json).
3. Consistência de chaves compartilhadas entre namespaces.
4. Integridade de placeholders (%s, %d, %.1f, %1$s, %%, {0}, \\n) e códigos de cor (§ / &).
5. Detector de linhas idênticas ao inglês (pt_br == en_us), separando exceções válidas de possíveis esquecimentos.
6. Auditoria rigorosa do glossário oficial de Black Clover PT-BR.
7. Alertas de estouro de UI (>160% do comprimento em inglês em chaves curtas de interface).
"""

from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
EXTRACTED_DIR = ROOT / "_extracted_new" if (ROOT / "_extracted_new").exists() else ROOT / "_extracted"
PACK_DIR = ROOT / "CloverKingdomRebirth-PTBR"

NAMESPACES = [
    "blockclover",
    "blockclover_christmas",
    "blockclover_combat",
    "blockclover_entrance",
    "blockclover_loot",
    "blockclover_npc",
    "blockclover_quests",
    "blockclover_questui",
    "blockclover_road",
    "blockclover_road_expansion",
    "blockclover_road_items",
    "blockclover_road_receipt",
    "blockclover_skilltree",
]

# Placeholders Java/Minecraft String.format reais (excluindo % literais seguidos de espaço + palavra)
FORMAT_SPEC_RE = re.compile(r"%(?:(\d+)\$)?([+#0,( -]*)(\d*)(?:\.(\d+))?([sdfFeEgGoxXcbBhHaAtTn%])")
BRACE_PH_RE = re.compile(r"\{[a-zA-Z0-9_.-]+\}")
COLOR_CODE_RE = re.compile(r"[§&][0-9a-fk-orxA-FK-ORX]")
UNICODE_ESCAPE_RE = re.compile(r"\\u[0-9a-fA-F]{4}")

# Termos literais proibidos pelo glossário (case-insensitive)
FORBIDDEN_TERMS: list[tuple[str, str]] = [
    (r"\brei\s+bruxo\b", "Usar 'Rei Mago' em vez de 'Rei Bruxo'"),
    (r"\btorre\s+do\s+grim[oó]rio\b", "Usar 'Torre dos Grimórios' em vez de 'Torre do Grimório'"),
    (r"\banti-magia\b", "Usar 'Antimagia' (sem hífen) em vez de 'Anti-Magia'"),
    (r"\bcavaleiros?\s+m[aá]gicos?\s+esquadr[aã]o\b", "Usar 'Esquadrão de Cavaleiros Mágicos'"),
    (r"\breino\s+do\s+trevo\b", "Usar 'Reino Clover' em vez de 'Reino do Trevo'"),
    (r"\breino\s+(?:de|do)\s+diamante\b", "Usar 'Reino Diamond'"),
    (r"\breino\s+(?:de|das)\s+espadas\b", "Usar 'Reino Spade'"),
    (r"\breino\s+(?:de|do)\s+cora[çc][aã]o\b", "Usar 'Reino Heart'"),
]

# Verificações positivas de glossário: se EN contém padrão A, PT deve conter padrão B
GLOSSARY_REQUIRED: list[tuple[str, str, str]] = [
    (r"\bWizard King\b", r"rei mago", "Wizard King -> Rei Mago"),
    (r"\bGrimoire Tower\b", r"torre dos grim[oó]rios", "Grimoire Tower -> Torre dos Grimórios"),
    (r"\bVault of Three Vows\b", r"cofre dos tr[eê]s votos", "Vault of Three Vows -> Cofre dos Três Votos"),
    (r"\bCinder Kiln\b", r"fornalha de cinzas", "Cinder Kiln -> Fornalha de Cinzas"),
    (r"\bHollow Belfry\b", r"campan[aá]rio oco", "Hollow Belfry -> Campanário Oco"),
    (r"\bHage Village\b", r"vila de hage", "Hage Village -> Vila de Hage"),
    (r"\bDemon Skull\b", r"cr[aâ]nio do dem[oô]nio", "Demon Skull -> Crânio do Demônio"),
    (r"\bAncient Tome\b", r"tomo antigo", "Ancient Tome -> Tomo Antigo"),
    (r"\bClover Kingdom\b", r"reino clover|clover kingdom: rebirth", "Clover Kingdom -> Reino Clover"),
    (r"\bDiamond Kingdom\b", r"reino diamond", "Diamond Kingdom -> Reino Diamond"),
    (r"\bSpade Kingdom\b", r"reino spade", "Spade Kingdom -> Reino Spade"),
    (r"\bHeart Kingdom\b", r"reino heart", "Heart Kingdom -> Reino Heart"),
]

# Exceções válidas onde pt_br == en_us é intencional (nomes próprios, siglas, cognatos idênticos, símbolos/números)
VALID_IDENTICAL_EXACT = {
    "Clover Kingdom: Rebirth",
    "Clover Kingdom: Rebirth %s",
    "Asta",
    "Yuno",
    "Noelle",
    "Noelle Silva",
    "Yami",
    "Yami Sukehiro",
    "William Vangeance",
    "Nozel",
    "Nozel Silva",
    "Fuegoleon",
    "Fuegoleon Vermillion",
    "Charlotte",
    "Charlotte Roselei",
    "Gueldre",
    "Gueldre Poizot",
    "Dorothy",
    "Dorothy Unsworth",
    "Rill",
    "Rill Boismortier",
    "Julius",
    "Julius Novachrono",
    "Licht",
    "Drouot",
    "Magna",
    "Magna Swing",
    "Luck",
    "Luck Voltia",
    "Mimosa",
    "Mimosa Vermillion",
    "Sekke",
    "Sekke Bronzazza",
    "Heath",
    "Heath Grice",
    "Lotus",
    "Lotus Whomalt",
    "Mars",
    "Revchi",
    "Revchi Salik",
    "Garrick Calder",
    "Nacht",
    "Marx",
    "Klaus",
    "Leopold",
    "Alecdora",
    "Hamon",
    "Nebra",
    "Kaiser",
    "Rades",
    "Nash",
    "Recca",
    "Aruru",
    "Hollo",
    "Salim",
    "Orsi",
    "Lily",
    "Hage",
    "Kikka",
    "Saussy",
    "Harpe",
    "Laevateinn",
    "Grand Slam",
    "GRAND SLAM",
    "Status",
    "STATUS",
    "Ki",
    "KI",
    "MP",
    "HP",
    "XP",
    "FPS",
    "UTC",
    "UUID",
    "OK",
    "Menu",
    "Normal",
    "Total",
    "Portal",
    "Combo",
    "Combos",
    "Original",
    "Extra",
    "Local",
    "Global",
    "Manual",
    "Horizontal",
    "Vertical",
    "Social",
    "Diagonal",
    "Material",
    "Natural",
    "Radial",
    "Minimal",
    "Nominal",
    "Neutral",
    "Rival",
    "Final",
    "Visual",
    "Simple",
    "Solo",
    "Aura",
    "Arena",
    "Mana",
    "MANA",
    "Moguro",
    "Iceeman__",
    "Camera",
    "MAX",
    "AFK",
    "Offline",
    "OFFLINE",
    "ONLINE",
    "%s ONLINE",
    "Ctrl + F",
    "Elite",
    "Jade",
    "Jab",
    "ENTER",
    "ESC",
    "Mineral",
    "Bronze",
    "Base",
    "Chances",
    "Classes",
    "Yule",
    "CONT.",
    "I",
    "II",
    "III",
    "ZOOM",
    "ZOOM x%s",
    "Mana %s",
    "+%s XP",
    "%s XP",
    "%s min",
    "%s d",
    "%s h %s min",
    "%s min %s s",
    "%1$s / %2$ss",
    "%s > %s",
    "T1",
    "T2",
    "T3",
    "N",
    "R",
    "E",
    "Q",
    "F",
    "G",
    "V",
    "X",
    "Z",
    "C",
}

UI_KEY_MARKERS = (
    ".screen.",
    ".hud.",
    ".gui.",
    ".button.",
    "key.",
    ".questui.",
    ".tab.",
    ".shop.tab",
    ".shop.view_",
    ".shop.rarity.",
    ".stat.",
    ".race.",
    ".class.",
    ".controls.",
)


def extract_placeholders(text: str) -> tuple[list[tuple[int | None, str]], int]:
    """
    Extrai especificadores printf reais e conta %% escapados.
    Ignora % seguido de espaço + letra comum (ex.: '25% more', '13% of').
    """
    specs: list[tuple[int | None, str]] = []
    escaped_pct = 0
    i = 0
    n = len(text)
    while i < n:
        if text[i] == "%":
            m = FORMAT_SPEC_RE.match(text, i)
            if m:
                pos_str, flags, width, prec, conv = m.groups()
                # Se flag for apenas espaço e não houver índice/largura/precisão e a conversão não for % nem s/d/f num contexto printf real,
                # verifica padrão '25% of' / '15% HP' (precedido por dígito)
                if i > 0 and text[i - 1].isdigit() and " " in flags and pos_str is None and not width and not prec:
                    i += 1
                    continue
                if conv == "%":
                    escaped_pct += 1
                else:
                    pos = int(pos_str) if pos_str else None
                    # Normaliza flags irrelevantes mas preserva precisão e tipo
                    norm = f"{width}{'.' + prec if prec else ''}{conv}"
                    specs.append((pos, norm))
                i = m.end()
                continue
        i += 1
    return specs, escaped_pct


def compare_placeholders(en: str, pt: str) -> list[str]:
    issues: list[str] = []
    en_specs, en_pct = extract_placeholders(en)
    pt_specs, pt_pct = extract_placeholders(pt)

    if en_pct != pt_pct:
        issues.append(f"contagem de '%%' divergente (EN={en_pct}, PT={pt_pct})")

    # Resolve cada especificador para (indice_1based, tipo_normalizado)
    def resolve(specs: list[tuple[int | None, str]]) -> list[tuple[int, str]]:
        out: list[tuple[int, str]] = []
        seq = 0
        for pos, typ in specs:
            if pos is None:
                seq += 1
                out.append((seq, typ))
            else:
                out.append((pos, typ))
        return out

    en_res = resolve(en_specs)
    pt_res = resolve(pt_specs)

    if len(en_res) != len(pt_res):
        issues.append(f"contagem de placeholders divergente (EN={en_specs}, PT={pt_specs})")
    else:
        # Compara multiconjunto de (indice, tipo) — permite reordenação quando PT usa posicionais!
        if Counter(en_res) != Counter(pt_res):
            issues.append(f"tipos/índices de placeholders divergentes (EN={en_res}, PT={pt_res})")

    # Brace placeholders {0}, {1}
    en_braces = Counter(BRACE_PH_RE.findall(en))
    pt_braces = Counter(BRACE_PH_RE.findall(pt))
    if en_braces != pt_braces:
        issues.append(f"placeholders {{N}} divergentes (EN={dict(en_braces)}, PT={dict(pt_braces)})")

    # Quebras de linha reais \n
    if en.count("\n") != pt.count("\n"):
        issues.append(f"quebras de linha '\\n' divergentes (EN={en.count(chr(10))}, PT={pt.count(chr(10))})")

    # Códigos de formatação § / &
    en_colors = Counter(COLOR_CODE_RE.findall(en))
    pt_colors = Counter(COLOR_CODE_RE.findall(pt))
    if en_colors != pt_colors:
        issues.append(f"códigos de cor divergentes (EN={dict(en_colors)}, PT={dict(pt_colors)})")

    return issues


def is_valid_identical(key: str, value: str) -> bool:
    v = value.strip()
    if v in VALID_IDENTICAL_EXACT:
        return True
    # Apenas placeholders, pontuação, números, símbolos ou unidades curtas (ex.: "%s", "%s/%s", "x%s", "%s/s", "+%s", "—")
    stripped = re.sub(r"%(?:\d+\$)?[sdf%]+|\{\d+\}|[\d\s.,:/+\-–—·()\[\]%xXsShHmM!?°'\"|]+", "", v)
    if stripped == "":
        return True
    # Nomes próprios em chaves de preset/personagem/capitão/fighter
    if any(m in key for m in (".preset.", ".captain.", ".kikka.sekke", ".kikka.william", ".kikka.kikka", ".fighter.fighter_")):
        return True
    # Comandos literais / valores técnicos entre parênteses
    if v.startswith("/") and " " not in v:
        return True
    # Rótulos de cor/opção que são só nome de personagem (ex.: "Asta", "Yuno", "Noelle", "Mars", "Magna", "Luck", "Mimosa", "Sekke", "Heath", "Lotus", "Revchi")
    if re.fullmatch(r"[A-Z][a-z]+(?: [A-Z][a-z]+)?", v) and v.split()[0] in {
        "Asta", "Yuno", "Noelle", "Yami", "William", "Nozel", "Fuegoleon", "Charlotte",
        "Gueldre", "Dorothy", "Rill", "Julius", "Licht", "Drouot", "Magna", "Luck",
        "Mimosa", "Sekke", "Heath", "Lotus", "Mars", "Revchi", "Garrick", "Nacht",
        "Marx", "Klaus", "Leopold", "Alecdora", "Hamon", "Nebra", "Kaiser", "Rades",
        "Nash", "Recca", "Aruru", "Hollo", "Salim", "Orsi", "Lily", "Kikka", "Hage",
        "Saussy", "Harpe", "Laevateinn", "Moguro", "Valkyrie", "Gorgon", "Sol", "Finral",
        "Vanessa", "Gauche", "Grey", "Gordon", "Charmy", "Zora", "Henry", "Secre", "Nero",
    }:
        return True
    return False


def check_json_file(path: Path, strict_format: bool = True) -> tuple[Any, list[str]]:
    errors: list[str] = []
    if not path.exists():
        return None, [f"Arquivo ausente: {path}"]
    raw = path.read_bytes()
    if strict_format and raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"UTF-8 BOM detectado em {path.relative_to(ROOT)}")
    if strict_format and b"\r\n" in raw:
        errors.append(f"Quebra de linha CRLF detectada em {path.relative_to(ROOT)} (esperado LF)")
    try:
        text = raw.decode("utf-8-sig" if not strict_format else "utf-8")
    except UnicodeDecodeError as exc:
        return None, [f"UTF-8 inválido em {path.relative_to(ROOT)}: {exc}"]
    if strict_format and UNICODE_ESCAPE_RE.search(text):
        errors.append(f"Escape \\uXXXX encontrado em {path.relative_to(ROOT)} (use ensure_ascii=False)")
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        return None, [f"JSON inválido em {path.relative_to(ROOT)}: {exc}"]
    return data, errors


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    ui_overflows: list[tuple[str, str, str, str, float]] = []
    identical_valid: list[tuple[str, str, str]] = []
    identical_suspect: list[tuple[str, str, str]] = []

    print("=== Validação do Resource Pack PT-BR — Clover Kingdom: Rebirth ===\n")

    # 1. Validar pack.mcmeta
    mcmeta_path = PACK_DIR / "pack.mcmeta"
    mcmeta, mcmeta_errs = check_json_file(mcmeta_path)
    errors.extend(mcmeta_errs)
    if isinstance(mcmeta, dict):
        pack_obj = mcmeta.get("pack")
        if not isinstance(pack_obj, dict):
            errors.append("pack.mcmeta: campo 'pack' ausente ou inválido")
        else:
            if "min_format" not in pack_obj or "max_format" not in pack_obj:
                errors.append("pack.mcmeta: 'min_format' e 'max_format' obrigatórios para Minecraft 26.2")
            if "supported_formats" in pack_obj:
                errors.append("pack.mcmeta: 'supported_formats' é proibido no Minecraft 26.2 (formato >= 65)")
            if not pack_obj.get("description"):
                errors.append("pack.mcmeta: 'description' ausente")
            print(f"[OK] pack.mcmeta válido: min_format={pack_obj.get('min_format')}, max_format={pack_obj.get('max_format')}")

    # 2. Validar todos os 9 namespaces de idioma
    total_keys = 0
    seen_across_ns: dict[str, tuple[str, str]] = {}

    for ns in NAMESPACES:
        en_path = EXTRACTED_DIR / "assets" / ns / "lang" / "en_us.json"
        pt_path = PACK_DIR / "assets" / ns / "lang" / "pt_br.json"

        en_data, en_errs = check_json_file(en_path, strict_format=False)
        pt_data, pt_errs = check_json_file(pt_path, strict_format=True)
        errors.extend(en_errs)
        errors.extend(pt_errs)
        if not isinstance(en_data, dict) or not isinstance(pt_data, dict):
            continue

        en_keys = list(en_data.keys())
        pt_keys = list(pt_data.keys())
        total_keys += len(en_keys)

        # Paridade estrita de chaves e ordem
        missing = [k for k in en_keys if k not in pt_data]
        extra = [k for k in pt_keys if k not in en_data]
        if missing:
            errors.append(f"[{ns}] {len(missing)} chave(s) faltando em pt_br.json: {missing[:5]}")
        if extra:
            errors.append(f"[{ns}] {len(extra)} chave(s) extras em pt_br.json: {extra[:5]}")
        if not missing and not extra and en_keys != pt_keys:
            errors.append(f"[{ns}] Ordem das chaves em pt_br.json difere de en_us.json")

        ns_ph_errs = 0
        ns_gloss_errs = 0
        for k in en_keys:
            if k not in pt_data:
                continue
            en_v = en_data[k]
            pt_v = pt_data[k]
            if not isinstance(pt_v, str):
                errors.append(f"[{ns}] {k}: valor não é string ({type(pt_v).__name__})")
                continue
            if en_v.strip() and not pt_v.strip():
                errors.append(f"[{ns}] {k}: tradução vazia")
                continue

            # Consistência de chaves compartilhadas entre namespaces
            if k in seen_across_ns:
                prev_ns, prev_val = seen_across_ns[k]
                if prev_val != pt_v:
                    errors.append(
                        f"[{ns}] Chave compartilhada '{k}' diverge entre {prev_ns} ({prev_val!r}) e {ns} ({pt_v!r})"
                    )
            else:
                seen_across_ns[k] = (ns, pt_v)

            # Placeholders & formatação
            ph_issues = compare_placeholders(en_v, pt_v)
            for issue in ph_issues:
                ns_ph_errs += 1
                errors.append(f"[{ns}] {k}: {issue} | EN={en_v!r} | PT={pt_v!r}")

            # Detector pt_br == en_us
            if pt_v == en_v:
                if is_valid_identical(k, en_v):
                    identical_valid.append((ns, k, en_v))
                else:
                    identical_suspect.append((ns, k, en_v))

            # Auditoria de termos proibidos no glossário
            pt_lower = pt_v.lower()
            for pat, msg in FORBIDDEN_TERMS:
                if re.search(pat, pt_lower):
                    ns_gloss_errs += 1
                    errors.append(f"[{ns}] {k}: Glossário proibido ({msg}) -> {pt_v!r}")

            # Auditoria positiva do glossário
            for en_pat, pt_pat, desc in GLOSSARY_REQUIRED:
                if re.search(en_pat, en_v) and not re.search(pt_pat, pt_lower):
                    ns_gloss_errs += 1
                    errors.append(f"[{ns}] {k}: Glossário obrigatório violado ({desc}) | EN={en_v!r} | PT={pt_v!r}")

            # Checagem de ausência de acentos/diacríticos (fontes bitmap ASCII do mod)
            if any(unicodedata.category(ch) == "Mn" for ch in unicodedata.normalize("NFD", pt_v)) or "º" in pt_v or "ª" in pt_v:
                errors.append(f"[{ns}] {k}: caractere acentuado/diacrítico encontrado -> {pt_v!r}")

            # Alerta de estouro de UI (>160% para rótulos curtos de interface)
            if any(m in k for m in UI_KEY_MARKERS) and 3 <= len(en_v) <= 30:
                ratio = len(pt_v) / len(en_v)
                if ratio > 1.60 and (len(pt_v) - len(en_v)) >= 5:
                    ui_overflows.append((ns, k, en_v, pt_v, ratio))

        print(
            f"  [{ns:24s}] chaves={len(en_keys):4d} | erros_ph={ns_ph_errs} | erros_gloss={ns_gloss_errs}"
        )

    print(f"\nTotal de chaves verificadas nos {len(NAMESPACES)} namespaces: {total_keys}")
    print(f"Chaves idênticas ao inglês (exceções válidas: nomes próprios/siglas): {len(identical_valid)}")
    print(f"Chaves idênticas ao inglês (SUSPEITAS — verificar): {len(identical_suspect)}")
    print(f"Avisos de tamanho de UI (>160% em rótulos curtos): {len(ui_overflows)}")
    print(f"ERROS CRÍTICOS: {len(errors)}")

    if identical_suspect:
        print("\n--- Chaves pt_br == en_us SUSPEITAS (possível esquecimento) ---")
        for ns, k, v in identical_suspect[:50]:
            print(f"  [{ns}] {k} = {v!r}")
        if len(identical_suspect) > 50:
            print(f"  ... e mais {len(identical_suspect) - 50}")
        warnings.append(f"{len(identical_suspect)} chave(s) suspeita(s) idêntica(s) ao inglês")

    if ui_overflows:
        print("\n--- Avisos de Estouro de UI (>160%) ---")
        for ns, k, en_v, pt_v, ratio in sorted(ui_overflows, key=lambda x: -x[4])[:40]:
            print(f"  [{ns}] {k} ({ratio*100:.0f}%): {en_v!r} -> {pt_v!r}")
        if len(ui_overflows) > 40:
            print(f"  ... e mais {len(ui_overflows) - 40}")

    if errors:
        print("\n--- ERROS CRÍTICOS ENCONTRADOS ---")
        for err in errors[:80]:
            print(f"  [ERRO] {err}")
        if len(errors) > 80:
            print(f"  ... e mais {len(errors) - 80} erro(s)")
        return 1

    print("\n[SUCESSO] Validação concluída com 0 erros críticos!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
