# Changelog

Todas as versões notáveis deste Resource Pack de tradução PT-BR para **Clover Kingdom: Rebirth** (Minecraft 26.2 / NeoForge) são documentadas aqui.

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
