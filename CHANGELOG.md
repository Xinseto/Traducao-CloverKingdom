# Changelog

Todas as versões notáveis deste Resource Pack de tradução PT-BR para **Clover Kingdom: Rebirth** (Minecraft 26.2 / NeoForge) são documentadas aqui.

## [v1.2.0] - 2026-12-31
**Compatível com:** Clover Kingdom: Rebirth `1.10.0` (Minecraft `26.2` / NeoForge)

### Adicionado
- Tradução completa de **38 novos namespaces** introduzidos na `1.10.0`:
  - **Vila de Saussy (`blockclover_saussy`):** 489 chaves.
  - **Arco da Masmorra (`blockclover_dungeon`, `blockclover_dungeon_pages`, `blockclover_dungeon_skills`):** 997 chaves.
  - **Invasão da Capital Real (`blockclover_capital`, `blockclover_capital_dungeons`, `blockclover_capital_pages`, `blockclover_capital_road`, `blockclover_capital_skills`):** 1.462 chaves.
  - **Habilidades e Páginas dos Esquadrões (`blockclover_squad_pages`, `blockclover_squad_skills`, `cotton_chapter`):** 986 chaves.
  - **Arco de Nean / Caverna de Neve / Olho do Sol da Meia-Noite e Licht (`blockclover_snow`, `blockclover_snow_after`, `blockclover_snow_encounters`, `blockclover_snow_eye`, `blockclover_snow_licht`, `blockclover_snow_pages`, `blockclover_snow_road`, `blockclover_snow_scenes`, `blockclover_snow_skills`, `blockclover_snow_support`):** 1.498 chaves.
  - **Legendas sonoras (`*_sounds` — 16 novos namespaces):** 123 chaves.
- **+6.994 chaves novas** traduzidas no total (incluindo +888 em `blockclover`, +188 em `blockclover_combat`, +178 em `blockclover_loot`, +146 em `blockclover_road_items`, +30 em `blockclover_npc`, +3 em `blockclover_quests`, +2 em `blockclover_questui`, +1 em `blockclover_road_expansion` e +1 em `blockclover_road_receipt`), elevando o total para **19.193 chaves** em **51 namespaces**.
- Descoberta dinâmica de todos os namespaces em `validate_translation.py`.

### Alterado
- Atualizadas **27 chaves modificadas** no original em inglês (`blockclover`: 11, `blockclover_quests`: 13, `blockclover_entrance`: 2, `blockclover_road`: 1), preservando integralmente as **12.172 chaves inalteradas** já revisadas.
- Aplicada normalização sem acentos (`strip_accents.py`) em todos os novos textos (fontes bitmap do mod na `1.10.0` permanecem apenas ASCII).
- Atualizado `pack.mcmeta` para `Clover Kingdom: Rebirth 1.10.0 (MC 26.2)` (formato `88`) e regerado `CloverKingdomRebirth-PTBR.zip`.

### Removido
- Removidas **28 chaves obsoletas** que deixaram de existir na `1.10.0` (`blockclover`: 7, `blockclover_quests`: 21).

## [v1.1.0] - 2026-12-24
**Compatível com:** Clover Kingdom: Rebirth `1.2.0` (Minecraft `26.2` / NeoForge)

### Adicionado
- Tradução completa de **4 novos namespaces** introduzidos na `1.2.0`:
  - `blockclover_entrance` (2.715 chaves — Exame de Admissão, novos grimórios e habilidades)
  - `blockclover_road_expansion` (1.181 chaves — expansão da Estrada de Kikka e novos eventos)
  - `blockclover_christmas` (235 chaves — evento de Natal)
  - `blockclover_road_receipt` (7 chaves — recibos e prévias de amuletos)
- **4.995 chaves novas** traduzidas no total (incluindo +789 em `blockclover`, +38 em `blockclover_road_items`, +27 em `blockclover_road` e +3 em `blockclover_quests`), elevando o total para **12.227 chaves** em **13 namespaces**.
- Validação automática de ausência de acentos/diacríticos e suporte aos 13 namespaces em `validate_translation.py`.

### Alterado
- Atualizadas **36 chaves modificadas** no original em inglês (`blockclover`: 24, `blockclover_road_items`: 9, `blockclover_road`: 3), preservando integralmente as **7.196 chaves inalteradas** já revisadas.
- Aplicada normalização sem acentos (`strip_accents.py`) em todos os novos textos (fontes bitmap do mod na `1.2.0` permanecem apenas ASCII).
- Atualizado `pack.mcmeta` para `Clover Kingdom: Rebirth 1.2.0 (MC 26.2)` (formato `88`) e regerado `CloverKingdomRebirth-PTBR.zip`.

### Removido
- Removidas **2 chaves obsoletas** de `blockclover` que não existem mais na `1.2.0` (`blockclover.screen.skilltree.notice.refund_one_plain` e `blockclover.screen.skilltree.notice.refund_many_named`).

## [v1.0.1] - 2026-12-14
**Compatível com:** Clover Kingdom: Rebirth `1.0.2` (Minecraft `26.2` / NeoForge)

### Corrigido
- Removidos acentos e diacríticos dos valores traduzidos nos 9 arquivos `pt_br.json` via `strip_accents.py`, pois as fontes bitmap customizadas do mod suportam apenas ASCII e exibiam `?` no lugar de letras acentuadas (ex.: `Grim?rio`, `Est?gio`).
- Adicionadas `Camera` e `MAX` às exceções válidas do `validate_translation.py` após remoção dos acentos.
- Gerado `CloverKingdomRebirth-PTBR.zip` atualizado (formato 88, Minecraft 26.2).

## [v1.0.0] - 2026-12-14
**Compatível com:** Clover Kingdom: Rebirth `1.0.2` (Minecraft `26.2` / NeoForge)

### Adicionado
- Estrutura inicial do Resource Pack (`pack.mcmeta` formato 88 para Minecraft 26.2 e `pack.png`).
- Tradução completa de **7.234 chaves** em **9 namespaces** (`blockclover`, `blockclover_combat`, `blockclover_loot`, `blockclover_npc`, `blockclover_quests`, `blockclover_questui`, `blockclover_road`, `blockclover_road_items`, `blockclover_skilltree`) com acentuação PT-BR integral e glossário oficial de *Black Clover*.
- Script `validate_translation.py` para auditoria automática de UTF-8 sem BOM, paridade/ordem de chaves, placeholders (`%s`, `%1$s`, `%%`, `{key.*}`), glossário e estouro de UI.
