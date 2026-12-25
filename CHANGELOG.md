# Changelog

Todas as versões notáveis deste Resource Pack de tradução PT-BR para **Clover Kingdom: Rebirth** (Minecraft 26.2 / NeoForge) são documentadas aqui.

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
