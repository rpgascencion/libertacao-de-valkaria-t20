# Jornada Heroica: A Libertação de Valkaria (Tormenta20 · Foundry VTT)

Adaptação completa para **Foundry VTT (v13 e v14)** e **Tormenta20 (1.5+ / 1.6+)** da campanha oficial ***Jornada Heroica: A Libertação de Valkaria*** (Níveis 1 a 20 — 20 Masmorras Divinas + Candeh'ssa + Recompensas).

## Instalação no Foundry VTT

Use o link do manifesto na aba **Módulos Complementares → Instalar Módulo**:

```
https://raw.githubusercontent.com/rpgascencion/libertacao-de-valkaria-t20/main/module.json
```

---

## Conteúdo dos 5 Compêndios LevelDB (`213 documentos`)

| Compêndio | Tipo | Qtd. | Descrição |
|---|---|---:|---|
| **Libertação de Valkaria — Aventuras (Importar)** | `Adventure` | **6** | Importador nativo 1-clique dividido em **Ato 0 (Prólogo & Candeh'ssa)** + **Atos 1 a 5 (Desafios 1–20 + Recompensas)** |
| **Libertação de Valkaria — Ameaças e NPCs** | `Actor` | **98** | **67 ameaças e guardiões oficiais** (ND 1/4 até ND S *Avatar de Valkaria* + 20 *Réplicas de Guardião*, com **496 ataques/poderes/magias roláveis embutidos**), **2 Perigos Complexos** (*Procurar Covil* ND 1 e *Oficina Mágica* ND 12) e os **29 NPCs de Interesse de Candeh'ssa** com benefícios de afinidade — todos com tokens `.webp` locais em molduras oficiais T20 (`1q`/`2q`/`3q`/`6q`/`pj`) |
| **Libertação de Valkaria — Itens, Distinções e Poderes** | `Item` | **64** | **O Desbravador** (6 formas roláveis), **Lágrima de Valkaria**, **O Ovo da Fênix**, **Pássaro de Fogo**, **Flâmula do Libertador**, **Distinção: Andarilho do Horizonte** (Marca + 5 poderes), **Distinção: Cavaleiro Libertador** (Marca + 5 poderes), **Origem: Criação dos Deuses** + todos os **23 poderes Escolhido dos Deuses** e os **13 poderes concedidos do Panteão Clássico** (*Glórienn, Keenn, Ragnar e Tauron*), com **34 Active Effects** |
| **Libertação de Valkaria — Mapas das 20 Masmorras** | `Scene` | **21** | **Candeh'ssa** + todas as **20 Masmorras Divinas** em `.webp` limpos sem numeração de mestre (Desafios 1–10 em mapas VTT coloridos + Desafios 11–20 editados a partir dos mapas oficiais sem círculos de sala, com spreads duplos integrados e grade métrica `1,5 m`) |
| **Libertação de Valkaria — Diários e Guias** | `JournalEntry` | **24** | Guia da Campanha & Panteão Clássico, Prólogo, Candeh'ssa (locais, interlúdio e 29 NPCs), todos os **20 Desafios Divinos** (Agrado aos Deuses, Efeito Ambiental, salas e enigmas) e Epílogo/Recompensas |

---

## Compatibilidade

- **Foundry VTT:** v13 (verificado) e v14 (conversão automática de efeitos `onuse` / `durationScene` via `scripts/compat-v14.mjs`).
- **Sistema:** Tormenta20 `1.5.0+` / `1.6+`.
- **100% autocontido:** zero URLs externas, todos os mapas, ilustrações e tokens locais em `.webp`.
