# Clover Kingdom: Rebirth — Tradução PT-BR

Resource Pack de tradução para Português do Brasil do mod **Clover Kingdom: Rebirth v1.10.0** (Black Clover) para **Minecraft Java 26.2 / NeoForge**.

## Compatibilidade

| Release | Versão do Mod | Minecraft / Loader | Observação |
| --- | --- | --- | --- |
| **v1.2.0** (recomendada) | **Clover Kingdom: Rebirth 1.10.0** | `26.2` (NeoForge) | 19.193 chaves em 51 namespaces (Saussy, Masmorra, Capital Real, Nean/Licht); sem acentos |
| **v1.1.0** | **Clover Kingdom: Rebirth 1.2.0** | `26.2` (NeoForge) | 12.227 chaves em 13 namespaces; sem acentos (fontes ASCII/bitmap do mod) |
| **v1.0.1** | **Clover Kingdom: Rebirth 1.0.2** | `26.2` (NeoForge) | Sem acentos (compatível com fontes ASCII/bitmap do mod) |
| **v1.0.0** | **Clover Kingdom: Rebirth 1.0.2** | `26.2` (NeoForge) | Com acentuação PT-BR integral |

- 19.193 chaves traduzidas em 51 namespaces (incluindo os arcos de Vila de Saussy, Masmorra, Invasão da Capital Real, QGs dos Esquadrões, Nean / Caverna de Neve / Olho do Sol da Meia-Noite e legendas sonoras).
- Terminologia alinhada à dublagem/legendas brasileiras de Black Clover (Rei Mago, Grimório, Antimagia, Touros Negros, etc.).
- `pack.mcmeta` no formato de Resource Pack do 26.2 (`min_format`/`max_format` = 88).

## Instalação

1. Baixe `CloverKingdomRebirth-PTBR.zip`.
2. Coloque o ZIP (sem extrair) na pasta `resourcepacks` do seu perfil (CurseForge: *Open Folder* → `resourcepacks`).
3. No jogo: **Opções → Pacotes de Recursos**, ative o pacote e selecione o idioma **Português (Brasil)**.

## Por que o texto não tem acentos?

As telas customizadas do mod usam fontes bitmap só com ASCII, então letras acentuadas aparecem como `?` (ex.: `Grim?rio`). Por isso os acentos foram removidos com `strip_accents.py`. O histórico do Git tem a versão acentuada, caso o mod passe a suportar esses caracteres.

## Estrutura

```
CloverKingdomRebirth-PTBR/      # Resource Pack (fonte)
  pack.mcmeta
  pack.png
  assets/<namespace>/lang/pt_br.json
CloverKingdomRebirth-PTBR.zip   # Pacote pronto para uso
validate_translation.py         # Validador (paridade de chaves, placeholders, glossário, UI)
strip_accents.py                # Remove acentos dos valores traduzidos
```

## Desenvolvimento

Requer Python 3.10+. Extraia o `.jar` do mod em `_extracted/` (ignorado pelo Git) e rode:

```powershell
python validate_translation.py
```

O validador compara cada `pt_br.json` com o `en_us.json` original e falha em caso de chave faltando/extra, ordem diferente, placeholders divergentes (`%s`, `%1$s`, `%%`, `{key.*}`), termos proibidos do glossário ou codificação inválida.

## Aviso

Projeto de fã, sem afiliação com o autor do mod nem com os detentores de Black Clover. O mod e seus assets pertencem aos respectivos autores; este repositório contém apenas os arquivos de tradução.
