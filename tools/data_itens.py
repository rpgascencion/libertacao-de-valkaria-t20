# -*- coding: utf-8 -*-
"""
Dados completos e oficiais de Itens, Artefatos, Parceiros, Distinções, Origem,
Poderes Escolhido dos Deuses (23 divindades) e Poderes Concedidos do Panteão Clássico
da Jornada Heroica: A Libertação de Valkaria (Tormenta20 JdA).
"""

SRC_BASE = "Libertação de Valkaria"

def ef_passivo(name, changes, icon="icons/svg/aura.svg"):
    return {
        "name": name,
        "icon": icon,
        "origin": None,
        "tint": "#ffffff",
        "disabled": False,
        "transfer": True,
        "duration": {"startTime": None, "seconds": None, "combat": None, "rounds": None, "turns": None, "startRound": None, "startTurn": None},
        "changes": changes,
        "flags": {"tormenta20": {"onuse": False, "durationScene": False}},
    }

def ef_onuse(name, changes, custo="", types=None, items="", automatic=False, aumenta=False, duration_scene=False, icon="icons/svg/aura.svg"):
    fl = {"onuse": True, "durationScene": duration_scene, "custo": str(custo), "items": items, "aumenta": aumenta}
    for t in (types or ["self"]):
        fl[t] = True
    return {
        "name": name,
        "icon": icon,
        "origin": None,
        "tint": "#ffffff",
        "disabled": not automatic,
        "transfer": True,
        "duration": {"startTime": None, "seconds": None, "combat": None, "rounds": None, "turns": None, "startRound": None, "startTurn": None},
        "changes": changes,
        "flags": {"tormenta20": fl},
    }

def ch(key, value, mode=2, priority=None):
    return {"key": key, "mode": mode, "value": str(value), "priority": priority}


# =============================================================================
# 1. ARTEFATOS, ARMAS E ITENS ESPECIAIS DA CAMPANHA
# =============================================================================
ARMAS_ESPECIAIS = [
    {
        "name": "O Desbravador (Mangual — Forma Padrão)",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/weapons/hammers/flail-spiked-gold.webp",
        "dano": "1d8", "criticoM": 19, "criticoX": 2, "tipoDano": "essencia",
        "ataqueBonus": 2, "empunhadura": "uma", "proficiencia": "marcial", "proposito": "corpo-a-corpo",
        "alcance": "curto", "espacos": 1, "preco": 0,
        "source": f"{SRC_BASE}, p. 182",
        "desc": (
            "<p><strong>Artefato (Arma pessoal de Valkaria).</strong> Durante suas andanças por Arton e pelos planos, antes do cativeiro, a Deusa da Ambição em geral adotava a aparência de uma aventureira armada com um mangual.</p>"
            "<p>O <strong>Desbravador</strong> é um <em>mangual preciso energético anticriatura</em> (todas, exceto humanos ou devotos de Valkaria) que conta como um <strong>cajado arcano</strong>. Ele permite lançar as magias <em>Amedrontar</em>, <em>Imobilizar</em> e <em>Dissipar Magia</em> (CD Car) e, quando seu usuário lança uma magia de dano, ela causa <strong>+1 ponto de dano por dado</strong>.</p>"
            "<p><strong>Transformação (Movimento):</strong> Refletindo o caráter inconstante de sua mestra, você pode gastar uma ação de movimento para transformar o Desbravador em uma das cinco armas alternativas (todas incluídas neste compêndio): <em>espada longa flamejante</em>, <em>lança congelante</em>, <em>maça elétrica</em>, <em>machado de guerra ameaçador</em> ou <em>pique defensor</em>, conservando todas as propriedades originais.</p>"
        ),
        "effects": [
            ef_onuse("Anticriatura (não humanos / não devotos de Valkaria)", [ch("ataque", "+4"), ch("dano", "+4d8")], types=["self"]),
            ef_onuse("Foco de Valkaria (+1 dano/dado em magias)", [ch("dano", "+1")], types=["spell"]),
        ],
    },
    {
        "name": "O Desbravador — Espada Longa Flamejante",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/weapons/swords/sword-guard-flaming-orange.webp",
        "dano": "1d8", "danoExtra": "1d6", "tipoDanoExtra": "fogo",
        "criticoM": 18, "criticoX": 2, "tipoDano": "corte",
        "ataqueBonus": 2, "empunhadura": "uma", "proficiencia": "marcial", "proposito": "corpo-a-corpo",
        "alcance": "curto", "espacos": 1, "preco": 0,
        "source": f"{SRC_BASE}, p. 182",
        "desc": "<p>Forma transformada de <strong>O Desbravador</strong> (ação de movimento): <em>espada longa flamejante</em> (1d8 corte + 1d6 fogo, preciso, energético, anticriatura, conta como cajado arcano, +1 dano/dado em magias, permite lançar <em>Amedrontar</em>, <em>Imobilizar</em> e <em>Dissipar Magia</em>).</p>",
        "effects": [ef_onuse("Anticriatura (+4 ataque, +4d8 dano)", [ch("ataque", "+4"), ch("dano", "+4d8")], types=["self"])],
    },
    {
        "name": "O Desbravador — Lança Congelante",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/weapons/polearms/spear-ice-blue.webp",
        "dano": "1d6", "danoExtra": "1d6", "tipoDanoExtra": "frio",
        "criticoM": 19, "criticoX": 2, "tipoDano": "perfuracao",
        "ataqueBonus": 2, "empunhadura": "uma", "proficiencia": "simples", "proposito": "corpo-a-corpo",
        "alcance": "curto", "espacos": 1, "preco": 0,
        "source": f"{SRC_BASE}, p. 182",
        "desc": "<p>Forma transformada de <strong>O Desbravador</strong> (ação de movimento): <em>lança congelante</em> (1d6 perfuração + 1d6 frio, preciso, energético, anticriatura, conta como cajado arcano).</p>",
        "effects": [ef_onuse("Anticriatura (+4 ataque, +4d8 dano)", [ch("ataque", "+4"), ch("dano", "+4d8")], types=["self"])],
    },
    {
        "name": "O Desbravador — Maça Elétrica",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/weapons/maces/mace-round-spiked-blue.webp",
        "dano": "1d8", "danoExtra": "1d6", "tipoDanoExtra": "eletricidade",
        "criticoM": 19, "criticoX": 2, "tipoDano": "impacto",
        "ataqueBonus": 2, "empunhadura": "uma", "proficiencia": "simples", "proposito": "corpo-a-corpo",
        "alcance": "curto", "espacos": 1, "preco": 0,
        "source": f"{SRC_BASE}, p. 182",
        "desc": "<p>Forma transformada de <strong>O Desbravador</strong> (ação de movimento): <em>maça elétrica</em> (1d8 impacto + 1d6 eletricidade, preciso, energético, anticriatura, conta como cajado arcano).</p>",
        "effects": [ef_onuse("Anticriatura (+4 ataque, +4d8 dano)", [ch("ataque", "+4"), ch("dano", "+4d8")], types=["self"])],
    },
    {
        "name": "O Desbravador — Machado de Guerra Ameaçador",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/weapons/axes/axe-battle-runed-glowing.webp",
        "dano": "1d12", "criticoM": 17, "criticoX": 3, "tipoDano": "corte",
        "ataqueBonus": 2, "empunhadura": "duas", "proficiencia": "marcial", "proposito": "corpo-a-corpo",
        "alcance": "curto", "espacos": 2, "preco": 0,
        "source": f"{SRC_BASE}, p. 182",
        "desc": "<p>Forma transformada de <strong>O Desbravador</strong> (ação de movimento): <em>machado de guerra ameaçador</em> (1d12 corte, margem de ameaça dobrada + preciso = 17/x3, energético, anticriatura, conta como cajado arcano).</p>",
        "effects": [ef_onuse("Anticriatura (+4 ataque, +4d8 dano)", [ch("ataque", "+4"), ch("dano", "+4d8")], types=["self"])],
    },
    {
        "name": "O Desbravador — Pique Defensor",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/weapons/polearms/pike-steel-gold.webp",
        "dano": "1d8", "criticoM": 19, "criticoX": 2, "tipoDano": "perfuracao",
        "ataqueBonus": 2, "empunhadura": "duas", "proficiencia": "marcial", "proposito": "corpo-a-corpo",
        "alcance": "curto", "espacos": 2, "preco": 0,
        "source": f"{SRC_BASE}, p. 182",
        "desc": "<p>Forma transformada de <strong>O Desbravador</strong> (ação de movimento): <em>pique defensor</em> (1d8 perfuração, alongada, +2 na Defesa, preciso, energético, anticriatura, conta como cajado arcano).</p>",
        "effects": [
            ef_passivo("Pique Defensor (+2 Defesa)", [ch("system.attributes.defesa.bonus", "+2")]),
            ef_onuse("Anticriatura (+4 ataque, +4d8 dano)", [ch("ataque", "+4"), ch("dano", "+4d8")], types=["self"]),
        ],
    },
]

EQUIPAMENTOS_ESPECIAIS = [
    {
        "name": "Lágrima de Valkaria",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/commodities/gems/gem-faceted-teardrop-pink.webp",
        "tipo": "acessorio", "espacos": 0, "preco": 0,
        "source": f"{SRC_BASE}, p. 49",
        "desc": (
            "<p><strong>Artefato Sagrado.</strong> Uma gema translúcida com reflexos lilases e dourados que funciona como a chave planar para acessar <strong>Candeh'ssa, o Refúgio dos Heróis</strong>, e a <strong>Antecâmara do Desafio</strong>.</p>"
            "<p>Permite que personagens de 1º nível iniciem a Jornada no Labirinto de Valkaria e, após a libertação da deusa, continua servindo como chave de acesso a Candeh'ssa como entreposto para os Reinos dos Deuses.</p>"
        ),
        "effects": [],
    },
    {
        "name": "O Ovo da Fênix",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/consumables/eggs/egg-speckled-orange.webp",
        "tipo": "acessorio", "espacos": 1, "preco": 0,
        "source": f"{SRC_BASE}, p. 139",
        "desc": (
            "<p><strong>Recompensa Especial (Desafio de Thyatis).</strong> O ovo deixado por Reyjane, a Fênix Guardiã. Para chocá-lo, um personagem deve gastar <strong>T$ 500</strong> e uma ação de interlúdio em Candeh'ssa para preparar um ninho de chamas e manter vigília sobre o ovo.</p>"
            "<p>Ao chocar, dá origem ao parceiro especial <strong>Pássaro de Fogo</strong> (fornece RD 5/trevas e permite usar o poder <em>Sortudo</em>; se já o possui, reduz seu custo em –1 PM).</p>"
        ),
        "effects": [],
    },
    {
        "name": "Flâmula do Libertador (Tabardo Aprimorado)",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/equipment/chest/tabard-red-gold.webp",
        "tipo": "vestuario", "espacos": 0, "preco": 0,
        "source": f"{SRC_BASE}, p. 186",
        "desc": (
            "<p><strong>Marca da Distinção: Cavaleiro Libertador.</strong> Um tabardo aprimorado com as cores da Ordem dos Cavaleiros Libertadores (+2 em Diplomacia). Conta também como um <strong>símbolo sagrado de Valkaria</strong> e, se usado em conjunto com uma armadura, <strong>não conta no limite de itens vestidos</strong>.</p>"
        ),
        "effects": [
            ef_passivo("Flâmula do Libertador (+2 Diplomacia)", [ch("system.pericias.dipl.bonus", "+2")]),
        ],
    },
    {
        "name": "Lembrança do Plano Natal",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/equipment/neck/amulet-round-engraved-gold.webp",
        "tipo": "acessorio", "espacos": 0, "preco": 0,
        "source": f"{SRC_BASE}, p. 189",
        "desc": "<p><strong>Item da Origem Criação dos Deuses.</strong> Uma relíquia vinda diretamente do Reino Divino de sua divindade criadora. Funciona como um <strong>símbolo sagrado</strong> do deus escolhido.</p>",
        "effects": [],
    },
]

# =============================================================================
# 2. PODERES, PARCEIROS, DISTINÇÕES, ORIGEM, ESCOLHIDO DOS DEUSES E PANTEÃO CLÁSSICO
# =============================================================================
PODERES = [
    # --- Recompensas Especiais ---
    {
        "name": "Pássaro de Fogo (Parceiro Especial)",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/creatures/birds/phoenix-flame-orange.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 139",
        "desc": "<p><strong>Parceiro Especial (Ovo da Fênix — Desafio de Thyatis).</strong> Você recebe <strong>redução de dano 5/trevas</strong> e pode usar o poder <em>Sortudo</em>. Se já possui este poder, em vez disso seu custo é reduzido em –1 PM.</p>",
        "effects": [ef_passivo("Pássaro de Fogo (RD 5/trevas)", [ch("system.tracos.resistencias.dano.value", "5")])],
    },
    {
        "name": "Imortalidade (Prêmio dos Libertadores)",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/magic/holy/chalice-glowing-gold-water.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 181",
        "desc": "<p><strong>Prêmio dos Libertadores.</strong> Concedido pela própria Valkaria após sua libertação. Você recebe <strong>imunidade a acertos críticos, cansaço, efeitos de metabolismo e veneno</strong> e a habilidade <strong>Maior que a Morte</strong> (<em>Ameaças de Arton</em>, p. 17). Ainda pode ser morto de formas violentas ou por efeitos mais perigosos.</p>",
        "effects": [],
    },
    {
        "name": "A Torre dos Libertadores (Base Planar)",
        "folder": "01. Artefatos e Recompensas",
        "img": "icons/environment/settlement/wizard-tower.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 182",
        "desc": "<p><strong>Prêmio dos Libertadores.</strong> O grupo recebe um castelo mágico voador como sua nova base de operações, capaz de viajar livremente entre os Planos dos Deuses e Arton, tornando-se uma localidade lendária comparável a Vectora ou à Academia Arcana.</p>",
        "effects": [],
    },

    # --- Distinção: Andarilho do Horizonte (p. 184–185) ---
    {
        "name": "Distinção: Andarilho do Horizonte (Guia e Admissão)",
        "folder": "02. Distinção — Andarilho do Horizonte",
        "img": "icons/tools/navigation/compass-brass-blue-red.webp",
        "tipo": "distincao", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 184–185",
        "desc": (
            "<p>Viajantes incessantes que desbravam todos os terrenos de Arton e atravessam o vazio entre os planos para explorar os Reinos dos Deuses.</p>"
            "<p><strong>Admissão:</strong> O candidato deve ter desbravado cada um dos dez tipos de terreno (aquático, ártico, colina, deserto, floresta, montanha, pântano, planície, subterrâneo e urbano) — passando uma aventura ou ao menos uma semana e um perigo complexo relevante em cada — além de visitar e desbravar pelo menos um outro plano de existência.</p>"
            "<p><strong>Marca da Distinção:</strong> <em>Trilheiro</em>.</p>"
            "<p><strong>Poderes:</strong> <em>Domínio de Terreno</em>, <em>Domínio Planar</em>, <em>Explorador do Horizonte</em>, <em>Já Vi de Tudo</em> e <em>Lá Onde Não Há Horizonte</em> (disponíveis a partir do 5º nível).</p>"
        ),
        "effects": [],
    },
    {
        "name": "Trilheiro (Marca — Andarilho do Horizonte)",
        "folder": "02. Distinção — Andarilho do Horizonte",
        "img": "icons/skills/movement/feet-winged-boots-glowing-yellow.webp",
        "tipo": "distincao", "execucao": "livre", "custo": 0,
        "source": f"{SRC_BASE}, p. 184",
        "desc": "<p><strong>Marca da Distinção (Andarilho do Horizonte).</strong> Uma vez por rodada você pode percorrer <strong>1,5m</strong> usando qualquer forma de deslocamento que possua. Esta habilidade exige liberdade de movimentos; você não pode usá-la se estiver de armadura pesada ou na condição imóvel.</p>",
        "effects": [],
    },
    {
        "name": "Domínio de Terreno",
        "folder": "02. Distinção — Andarilho do Horizonte",
        "img": "icons/environment/wilderness/terrain-forest-gray.webp",
        "tipo": "distincao", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 184–185",
        "desc": (
            "<p><strong>Distinção: Andarilho do Horizonte.</strong> Escolha dois entre os tipos de terreno abaixo. Você recebe os benefícios dos terrenos escolhidos mesmo que não esteja em terreno deste tipo. Pode escolher este poder outras vezes para terrenos diferentes.</p>"
            "<ul>"
            "<li><strong>Aquático:</strong> Deslocamento de natação 9m (ou +3m) e ignora penalidade de armadura para nadar.</li>"
            "<li><strong>Ártico:</strong> Redução de frio 5 e pode gastar 1 PM para arma empunhada causar +1d6 frio até o fim da cena.</li>"
            "<li><strong>Colina:</strong> +2 em testes de ataque; se estiver em posição elevada, +2 na Defesa contra criaturas abaixo.</li>"
            "<li><strong>Deserto:</strong> Redução de fogo 5 e imunidade a cansaço.</li>"
            "<li><strong>Floresta:</strong> +2 em Furtividade; sob cobertura, recebe camuflagem leve.</li>"
            "<li><strong>Montanha:</strong> Redução de eletricidade 5 e deslocamento de escalada 9m (ou +3m).</li>"
            "<li><strong>Pântano:</strong> Redução de ácido 5 e resistência a veneno +5.</li>"
            "<li><strong>Planície:</strong> +2 em Atletismo e deslocamento +3m.</li>"
            "<li><strong>Subterrâneo:</strong> Visão no escuro (ou alcance aumenta para médio).</li>"
            "<li><strong>Urbano:</strong> Redução de psíquico 5 e pode usar Sobrevivência no lugar de Diplomacia e Investigação.</li>"
            "</ul>"
            "<p><em>Pré-requisitos:</em> treinado em Conhecimento, Fortitude e Sobrevivência.</p>"
        ),
        "effects": [
            ef_onuse("Ártico (+1d6 dano de frio até o fim da cena)", [ch("dano", "+1d6")], custo="1", types=["attack"], duration_scene=True),
        ],
    },
    {
        "name": "Domínio Planar",
        "folder": "02. Distinção — Andarilho do Horizonte",
        "img": "icons/magic/movement/portal-vortex-orange.webp",
        "tipo": "distincao", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 185",
        "desc": "<p><strong>Distinção: Andarilho do Horizonte.</strong> Você aprende e pode lançar a magia <em>Salto Dimensional</em>. Além disso, se estiver em um terreno para o qual possua Domínio de Terreno, pode gastar oito horas para procurar um atalho para um plano específico. Faça um teste de Sobrevivência (CD 30); se passar, pode lançar <em>Viagem Planar</em> com esse destino. <em>Pré-requisitos:</em> três outros poderes de andarilho do horizonte.</p>",
        "effects": [],
    },
    {
        "name": "Explorador do Horizonte",
        "folder": "02. Distinção — Andarilho do Horizonte",
        "img": "icons/environment/wilderness/mountain-peak-snow.webp",
        "tipo": "distincao", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 185",
        "desc": "<p><strong>Distinção: Andarilho do Horizonte.</strong> Quando está em um terreno para o qual possua Domínio de Terreno e Explorador, o bônus fornecido por Explorador se aplica a todos os seus testes de perícia e aumenta em +1 para cada dois outros poderes de Andarilho do Horizonte que você possui. <em>Pré-requisitos:</em> Domínio de Terreno, Explorador.</p>",
        "effects": [],
    },
    {
        "name": "Já Vi de Tudo",
        "folder": "02. Distinção — Andarilho do Horizonte",
        "img": "icons/magic/perception/eye-ringed-glow-angry-teal.webp",
        "tipo": "distincao", "execucao": "movimento", "custo": 0,
        "source": f"{SRC_BASE}, p. 185",
        "desc": "<p><strong>Distinção: Andarilho do Horizonte.</strong> Você pode usar Sobrevivência para identificar qualquer tipo de criatura como uma ação de movimento (em vez de padrão). Além disso, aprende e pode lançar <em>Suporte Ambiental</em>. Caso aprenda novamente a magia, seu custo diminui em –1 PM. <em>Pré-requisito:</em> Domínio de Terreno.</p>",
        "effects": [],
    },
    {
        "name": "Lá Onde Não Há Horizonte",
        "folder": "02. Distinção — Andarilho do Horizonte",
        "img": "icons/magic/unholy/orb-beam-pink.webp",
        "tipo": "distincao", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 185",
        "desc": "<p><strong>Distinção: Andarilho do Horizonte.</strong> Você recebe <strong>+5 em testes de resistência contra efeitos da Tormenta</strong>, suas criaturas e devotos de Aharadak. Além disso, sempre que perde PM por um efeito (como Insanidade da Tormenta), essa perda é reduzida em –1 PM (–1 adicional para cada dois outros poderes de andarilho do horizonte). Conta como Domínio de Terreno (área de Tormenta). <em>Pré-requisitos:</em> ter sobrevivido a uma incursão em área de Tormenta, quatro outros poderes de Andarilho do Horizonte.</p>",
        "effects": [
            ef_onuse("Resistência contra Tormenta (+5)", [ch("pericia", "+5")], types=["skill"]),
        ],
    },

    # --- Distinção: Cavaleiro Libertador (p. 186–187) ---
    {
        "name": "Distinção: Cavaleiro Libertador (Guia e Admissão)",
        "folder": "03. Distinção — Cavaleiro Libertador",
        "img": "icons/equipment/shield/heater-steel-winged-gold.webp",
        "tipo": "distincao", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 186–187",
        "desc": (
            "<p>Inspirados pelas batalhas dos Libertadores de Valkaria, estes cavaleiros desafiam qualquer tirania ou perigo impossível para inspirar seus companheiros.</p>"
            "<p><strong>Admissão:</strong> Ser devoto de Valkaria, encontrar a sede da Ordem dos Libertadores em Deheon, realizar um ato heroico de grandeza que represente perigo real para todo o grupo e espalhar a notícia para inspirar outros, sendo então convocado e sagrado pela Ordem.</p>"
            "<p><strong>Marca da Distinção:</strong> <em>Flâmula do Libertador</em> (tabardo aprimorado / símbolo sagrado de Valkaria que não conta no limite de itens vestidos).</p>"
            "<p><strong>Poderes:</strong> <em>Inspirar Bravura</em>, <em>Campeão da Deusa</em>, <em>Desafiar o Perigo</em>, <em>Habilidade de Herói</em> e <em>Por Valkaria!</em> (disponíveis a partir do 5º nível).</p>"
        ),
        "effects": [],
    },
    {
        "name": "Flâmula do Libertador (Marca — Cavaleiro Libertador)",
        "folder": "03. Distinção — Cavaleiro Libertador",
        "img": "icons/sundries/flags/banner-flag-red-white.webp",
        "tipo": "distincao", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 186",
        "desc": "<p><strong>Marca da Distinção (Cavaleiro Libertador).</strong> Você recebe um tabardo aprimorado com as cores da Ordem (+2 Diplomacia), que conta também como símbolo sagrado de Valkaria. Se usado em conjunto com uma armadura, não conta no limite de itens vestidos.</p>",
        "effects": [],
    },
    {
        "name": "Inspirar Bravura",
        "folder": "03. Distinção — Cavaleiro Libertador",
        "img": "icons/magic/holy/angel-winged-humanoid-blue.webp",
        "tipo": "distincao", "execucao": "livre", "custo": 2,
        "source": f"{SRC_BASE}, p. 186",
        "desc": "<p><strong>Distinção: Cavaleiro Libertador.</strong> Você pode gastar 2 PM para gerar uma aura com 9m de raio. Você e seus aliados dentro da área recebem <strong>+2 em rolagens de dano e em testes de resistência contra efeitos mentais, de medo e de movimento</strong>. Para cada dois outros poderes de cavaleiro libertador que você possui, quando ativa a aura pode gastar +1 PM para aumentar os bônus em +1. <em>Pré-requisitos:</em> Car 2, treinado em Diplomacia, devoto de Valkaria.</p>",
        "effects": [
            ef_onuse("Aura Inspirar Bravura (+2 dano e resistências)", [ch("dano", "+2")], custo="2", types=["self"], duration_scene=True),
        ],
    },
    {
        "name": "Campeão da Deusa",
        "folder": "03. Distinção — Cavaleiro Libertador",
        "img": "icons/magic/holy/prayer-hands-glowing-yellow.webp",
        "tipo": "distincao", "execucao": "movimento", "custo": 2,
        "source": f"{SRC_BASE}, p. 186",
        "desc": "<p><strong>Distinção: Cavaleiro Libertador.</strong> Você pode gastar uma ação de movimento e 2 PM para receber um poder concedido de Valkaria até o fim da cena ou até usar este poder novamente. <em>Pré-requisitos:</em> treinado em Religião, Inspirar Bravura.</p>",
        "effects": [],
    },
    {
        "name": "Desafiar o Perigo",
        "folder": "03. Distinção — Cavaleiro Libertador",
        "img": "icons/skills/melee/strike-sword-slashing-red.webp",
        "tipo": "distincao", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 186–187",
        "desc": "<p><strong>Distinção: Cavaleiro Libertador.</strong> Você recebe <strong>+1 em testes de perícia e na Defesa</strong> quando luta em desvantagem (contra um grupo pelo menos duas vezes maior que o seu) ou quando combate sozinho um adversário de ND igual ou superior ao seu nível. Esses bônus aumentam em +1 para cada dois outros poderes de cavaleiro libertador que você possui. <em>Pré-requisitos:</em> Coragem Total, Inspirar Bravura.</p>",
        "effects": [
            ef_onuse("Desafiar o Perigo (+1 perícias/Defesa em desvantagem)", [ch("pericia", "+1")], types=["skill"]),
        ],
    },
    {
        "name": "Habilidade de Herói",
        "folder": "03. Distinção — Cavaleiro Libertador",
        "img": "icons/magic/control/buff-strength-muscle-damage-orange.webp",
        "tipo": "distincao", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 187",
        "desc": "<p><strong>Distinção: Cavaleiro Libertador.</strong> Você recebe <strong>+1 em um atributo a sua escolha</strong>. Se possuir todos os cinco poderes de cavaleiro libertador, você recebe +1 em outro atributo a sua escolha. <em>Pré-requisito:</em> Inspirar Bravura.</p>",
        "effects": [],
    },
    {
        "name": "Por Valkaria!",
        "folder": "03. Distinção — Cavaleiro Libertador",
        "img": "icons/magic/holy/barrier-shield-winged-blue.webp",
        "tipo": "distincao", "execucao": "padrao", "custo": 2,
        "source": f"{SRC_BASE}, p. 187",
        "desc": "<p><strong>Distinção: Cavaleiro Libertador.</strong> Você pode gastar uma ação padrão e 2 PM para compartilhar uma bênção de Valkaria. Escolha um poder concedido de Valkaria que você possua e qualquer número de aliados em alcance curto; eles recebem o poder escolhido até o fim da cena (termina se você perder o poder concedido). <em>Pré-requisito:</em> Habilidade de Herói.</p>",
        "effects": [],
    },

    # --- Origem: Criação dos Deuses (p. 189) ---
    {
        "name": "Origem: Criação dos Deuses",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/holy/meditation-chi-focus-blue.webp",
        "tipo": "origem", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 189–190",
        "desc": (
            "<p>Você foi criado por um dos deuses maiores de Arton a partir de sua própria essência divina, mas deixou seu plano natal muito cedo.</p>"
            "<p><strong>Benefício:</strong> Escolha um deus maior (ou determine aleatoriamente / a cargo do mestre para receber <strong>+1 PM</strong> adicional — quadro <em>Escolhas dos Deuses</em>, p. 190). Você se torna um <strong>espírito</strong>, mantendo as características de seu tipo original, recebe <strong>redução de dano 5</strong> conforme a energia canalizada pelo deus (trevas para energia positiva, luz para energia negativa, ou à escolha para ambas) e recebe o poder geral <strong>Escolhido dos Deuses</strong> da divindade escolhida.</p>"
            "<p><strong>Itens:</strong> Uma <em>Lembrança do Plano Natal</em> (funciona como símbolo sagrado do deus escolhido).</p>"
        ),
        "effects": [],
    },

    # --- 23 Poderes Gerais: Escolhido dos Deuses (p. 189–191) ---
    {
        "name": "Escolhido de Aharadak",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/unholy/hand-claw-glow-orange.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 189",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Alterações físicas grotescas semelhantes às de um lefou. Você se torna <strong>imune a metamorfose</strong> e recebe <strong>+2 em uma perícia a sua escolha</strong> (não cumulativo com Deformidade dos lefou). Conta como um poder da Tormenta. <em>Pré-requisito:</em> origem Criação dos Deuses ou grande serviço prestado ao deus.</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Allihanna",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/nature/wolf-paw-glow-green.webp",
        "tipo": "geral", "execucao": "completa", "custo": 2,
        "source": f"{SRC_BASE}, p. 189",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Característica física animal. Você pode falar com animais (como <em>Voz Divina</em>; se já faz isso, recebe +2 em Adestramento) e, em terreno natural, pode gastar uma ação completa e 2 PM para invocar um animal que atua como parceiro iniciante de um tipo a sua escolha até ser dispensado ou até o fim do dia.</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Arsenal / Keenn",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/skills/melee/weapons-crossed-swords-red.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 189",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Você projeta uma aura de austeridade e perigo: sofre <strong>–2 em Diplomacia</strong>, mas recebe <strong>+1 em testes de ataque e na margem de ameaça com armas</strong>. Estes bônus são dobrados enquanto você estiver com menos da metade de seus PV.</p>",
        "effects": [
            ef_passivo("Escolhido de Arsenal/Keenn (–2 Diplomacia)", [ch("system.pericias.dipl.bonus", "-2")]),
            ef_onuse("Escolhido de Arsenal/Keenn (+1 ataque e margem)", [ch("ataque", "+1"), ch("criticoM", "-1")], types=["attack"], automatic=True),
        ],
    },
    {
        "name": "Escolhido de Azgher",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/fire/flame-burning-eye.webp",
        "tipo": "geral", "execucao": "movimento", "custo": 1,
        "source": f"{SRC_BASE}, p. 189",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Pupilas como chamas em movimento. Você pode gastar uma ação de movimento e 1 PM para gerar uma aura solar de 9m de raio (sustentada) que ilumina como luz do sol e causa <strong>1d6 de dano de fogo</strong> no início de seus turnos a criaturas a sua escolha na área. Paladinos de Azgher podem sustentar junto com Aura Sagrada por apenas 1 PM.</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Glórienn",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/weapons/bows/bow-ornamental-gold.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 189",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Perfeição quase élfica. Você recebe <strong>+2 em testes de perícias baseadas em Carisma contra não elfos</strong> e, uma vez por cena, ao passar em um teste de perícia baseada em Carisma, recebe 2 PM temporários.</p>",
        "effects": [ef_onuse("Escolhido de Glórienn (+2 Carisma contra não elfos)", [ch("pericia", "+2")], types=["skill"])],
    },
    {
        "name": "Escolhido de Hyninn",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/creatures/mammals/fox-orange.webp",
        "tipo": "geral", "execucao": "livre", "custo": 1,
        "source": f"{SRC_BASE}, p. 189",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Você possui um familiar raposa (deslocamento 12m) que fornece <strong>+2 em Furtividade</strong>. Uma vez por rodada, pode gastar 1 PM para trocar de lugar com ela (até 30m, com linha de visão). Reaparece após 24h se perdida.</p>",
        "effects": [ef_passivo("Familiar Raposa (+2 Furtividade)", [ch("system.pericias.furt.bonus", "+2")])],
    },
    {
        "name": "Escolhido de Kallyadranoch",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/creatures/reptiles/dragon-horned-blue.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 189",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Parte do seu corpo possui escamas dracônicas. Você aprende e pode lançar uma magia de 1º círculo de ácido, eletricidade, fogo, frio, luz ou trevas a sua escolha (atributo-chave Carisma). Caso aprenda novamente, seu custo diminui em –1 PM.</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Khalmyr",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/tools/laboratory/scales-balance-gold.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 189",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Aparência altiva e nobre. Você tem <strong>imunidade a encantamento e efeitos de confusão</strong>, e efeitos que causam perda de vida contínua (como sangramento) em você causam apenas metade do efeito máximo (arredondado para baixo).</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Lena",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/light/orb-lightbulb-gray.webp",
        "tipo": "geral", "execucao": "reacao", "custo": 0,
        "source": f"{SRC_BASE}, p. 189–190",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Uma pequena esfera de luz flutua ao seu redor (ilumina como tocha ao seu comando). Sempre que uma criatura em alcance curto sofre dano, você pode transferir até 5 pontos desse dano para a esfera (armazena até metade dos seus PV; elimina por dia o total de PV recuperado por descanso).</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Lin-Wu",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/weapons/swords/katana-curved-silver.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 190",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Cabelos prateados como um dragão celestial. Você segue as Obrigações & Restrições de Lin-Wu, mas projeta uma <strong>aura de honradez de 9m</strong>: criaturas na área sofrem –5 em Enganação e Furtividade e você e seus aliados recebem <strong>+2 em Vontade</strong>.</p>",
        "effects": [ef_passivo("Aura de Honradez (+2 Vontade)", [ch("system.pericias.vont.bonus", "+2")])],
    },
    {
        "name": "Escolhido de Marah",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/life/heart-glowing-red.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 190",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Beleza e graça celestiais. Você recebe <strong>+2 em Adestramento, Atuação e Diplomacia</strong> e emana uma aura de calmaria de 9m (criaturas na área sofrem –2 em testes de ataque e rolagens de dano).</p>",
        "effects": [
            ef_passivo("Escolhido de Marah (+2 Ades/Atua/Dipl)", [
                ch("system.pericias.ades.bonus", "+2"),
                ch("system.pericias.atua.bonus", "+2"),
                ch("system.pericias.dipl.bonus", "+2"),
            ]),
        ],
    },
    {
        "name": "Escolhido de Megalokk",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/creatures/claws/claw-bear-paw-swipe-red.webp",
        "tipo": "geral", "execucao": "livre", "custo": 1,
        "source": f"{SRC_BASE}, p. 190",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Aparência feral. Você recebe uma <strong>arma natural (1d6, x2)</strong> escolhida entre cauda (impacto), chifres (perfuração) ou mordida (perfuração). Uma vez por rodada, ao usar agredir com outra arma, pode gastar 1 PM para fazer um ataque corpo a corpo extra com essa arma.</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Nimb",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/sundries/gaming/dice-runed-brown.webp",
        "tipo": "geral", "execucao": "livre", "custo": 1,
        "source": f"{SRC_BASE}, p. 190",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Uma característica estética do seu corpo muda periodicamente. Você pode gastar 1 PM para receber <strong>+2 em um atributo aleatório</strong> até o fim da cena (não fornece PV, PM ou perícias extras; não cumulativo no mesmo atributo).</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Oceano",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/water/wave-water-blue.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 190",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Você possui guelras e membranas entre os dedos, pode respirar debaixo d'água e recebe <strong>deslocamento de natação igual ao seu deslocamento normal</strong> (se já possui natação, recebe camuflagem total dentro d'água).</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Ragnar",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/death/skull-horned-white-purple.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 190",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Traços goblinoides perceptíveis. Você recebe <strong>+1 em rolagens de dano</strong> e, uma vez por rodada, quando reduz um inimigo a 0 PV, recupera 1 PM.</p>",
        "effects": [ef_onuse("Escolhido de Ragnar (+1 dano)", [ch("dano", "+1")], types=["attack"], automatic=True)],
    },
    {
        "name": "Escolhido de Sszzaas",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/creatures/reptiles/serpent-horned-green.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 190–191",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Sob escuridão total seus olhos ficam amarelados com pupilas verticais; fora isso, você é exageradamente comum. Recebe <strong>+2 em Furtividade</strong> e, ao passar por 10 ou mais em Furtividade oposto a uma criatura lacaio, ela esquece que você esteve presente na cena.</p>",
        "effects": [ef_passivo("Escolhido de Sszzaas (+2 Furtividade)", [ch("system.pericias.furt.bonus", "+2")])],
    },
    {
        "name": "Escolhido de Tanna-Toh",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/sundries/books/book-open-purple.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 191",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Você possui uma mecha branca em seus cabelos. Uma vez por cena, ao passar em um teste de Conhecimento, Guerra, Misticismo, Nobreza ou Religião, recebe <strong>+1d6</strong> para usar como bônus em outro teste de perícia relacionado na mesma cena.</p>",
        "effects": [ef_onuse("Inspiração do Conhecimento (+1d6)", [ch("pericia", "+1d6")], types=["skill"])],
    },
    {
        "name": "Escolhido de Tauron",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/creatures/mammals/bull-horns-eyes-glowin-orange.webp",
        "tipo": "geral", "execucao": "livre", "custo": 2,
        "source": f"{SRC_BASE}, p. 191",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Seus pés são cascos como os de um minotauro. Ao fazer um teste de Força ou perícia baseada em Força, pode gastar 2 PM para receber <strong>+4 nesse teste</strong> (custo reduzido em –1 PM se estiver adjacente a um aliado indefeso).</p>",
        "effects": [ef_onuse("Escolhido de Tauron (+4 teste de Força)", [ch("pericia", "+4")], custo="2", types=["skill"])],
    },
    {
        "name": "Escolhido de Tenebra",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/unholy/silhouette-robe-evil-glow.webp",
        "tipo": "geral", "execucao": "livre", "custo": 2,
        "source": f"{SRC_BASE}, p. 191",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Uma parte do seu corpo é negra como uma noite sem luar. Você pode pagar 2 PM para emanar uma <strong>aura de sombras de 9m</strong> (sustentada): você e seus aliados na área recebem camuflagem leve por escuridão leve, redução de luz 5 e <strong>+5 em Furtividade</strong>.</p>",
        "effects": [ef_onuse("Aura de Sombras (+5 Furtividade, RD luz 5)", [ch("system.pericias.furt.bonus", "+5")], custo="2", types=["self"], duration_scene=True)],
    },
    {
        "name": "Escolhido de Thwor",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/weapons/axes/axe-double-engraved-runes.webp",
        "tipo": "geral", "execucao": "livre", "custo": 0,
        "source": f"{SRC_BASE}, p. 191",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Você possui a Roda do Akzath gravada em suas costas. Uma vez por cena, pode receber <strong>+2 em um teste de uma perícia</strong> que esteja usando pela primeira vez naquela cena.</p>",
        "effects": [ef_onuse("Roda do Akzath (+2 perícia)", [ch("pericia", "+2")], types=["skill"])],
    },
    {
        "name": "Escolhido de Thyatis",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/fire/flame-burning-embers-orange.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 191",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Cabelos vermelhos e ondulados como chamas. Você aprende e pode lançar <em>Orientação</em>, mas apenas em você. Se aprender novamente esta magia, seu custo diminui em –1 PM.</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Valkaria",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/light/explosion-star-glow-silhouette.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 191",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Marcas e tons avermelhados como os da deusa. No início de cada aventura, escolha um objetivo específico e uma perícia relacionada (com aprovação do mestre). Até o fim da aventura, você se torna treinado nessa perícia ou, se já for treinado, recebe <strong>+2 nela</strong>.</p>",
        "effects": [],
    },
    {
        "name": "Escolhido de Wynna",
        "folder": "04. Origem — Criação dos Deuses",
        "img": "icons/magic/symbols/runes-star-magenta.webp",
        "tipo": "geral", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 191",
        "desc": "<p><strong>Poder Geral (Escolhido dos Deuses).</strong> Uma runa mística tatuada em seu corpo. Escolha Inteligência, Sabedoria ou Carisma: você soma o atributo escolhido em seu <strong>total de PM</strong> (limitado pelo seu nível).</p>",
        "effects": [],
    },

    # --- 13 Poderes Concedidos do Panteão Clássico (Glórienn, Keenn, Ragnar, Tauron — p. 12–14) ---
    {
        "name": "Arquearia de Outrora (Glórienn)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/weapons/bows/longbow-recurve-brown.webp",
        "tipo": "concedido", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 12",
        "desc": "<p><strong>Poder Concedido — Glórienn.</strong> Você recebe proficiência em arco longo. Além disso, considera todos os arcos como armas preferidas de Glórienn e, se tiver a habilidade Golpe Divino, pode usá-la em ataques à distância com arcos.</p>",
        "effects": [],
    },
    {
        "name": "Beleza Protetora (Glórienn)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/magic/defensive/shield-barrier-flaming-pentagon-magenta.webp",
        "tipo": "concedido", "execucao": "reacao", "custo": 1,
        "source": f"{SRC_BASE}, p. 12",
        "desc": "<p><strong>Poder Concedido — Glórienn.</strong> Quando faz um teste de resistência ou de perícia para resistir a uma manobra de combate, você pode gastar 1 PM para somar seu <strong>Carisma</strong> nesse teste.</p>",
        "effects": [ef_onuse("Beleza Protetora (+@car)", [ch("pericia", "+@car")], custo="1", types=["skill"])],
    },
    {
        "name": "Esgrima do Povo Ancestral (Glórienn)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/weapons/swords/sword-guard-steel-gold.webp",
        "tipo": "concedido", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 12",
        "desc": "<p><strong>Poder Concedido — Glórienn.</strong> Você pode usar sua Destreza em vez de Força nos testes de ataque e rolagens de dano com espadas curtas, espadas longas e floretes. Se tiver Acuidade com Arma, em vez disso recebe <strong>+1 em testes de ataque e rolagens de dano</strong> com estas armas.</p>",
        "effects": [ef_onuse("Esgrima do Povo Ancestral (+1 ataque/dano com Acuidade)", [ch("ataque", "+1"), ch("dano", "+1")], types=["attack"])],
    },
    {
        "name": "Vingança Élfica (Glórienn)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/skills/melee/strike-dagger-white-orange.webp",
        "tipo": "concedido", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 12",
        "desc": "<p><strong>Poder Concedido — Glórienn.</strong> Você recebe <strong>+1d6 em rolagens de dano</strong> contra goblinoides (goblins, hobgoblins e bugbears) e duyshidakk.</p>",
        "effects": [ef_onuse("Vingança Élfica (+1d6 vs goblinoides/duyshidakk)", [ch("dano", "+1d6")], types=["attack"])],
    },
    {
        "name": "Aura Bélica (Keenn)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/magic/fire/explosion-fireball-medium-red-orange.webp",
        "tipo": "concedido", "execucao": "livre", "custo": 2,
        "source": f"{SRC_BASE}, p. 12–13",
        "desc": "<p><strong>Poder Concedido — Keenn.</strong> Você pode gastar 2 PM para gerar uma aura belicosa de 9m de raio até o fim da cena. Criaturas que entrarem ou começarem o turno nela devem fazer Vontade (CD Car; +5 para códigos de não violência). Se falharem, devem fazer ao menos uma ação hostil contra a criatura de menor atitude (mais próxima em caso de empate). Quem passa fica imune por 1 dia.</p>",
        "effects": [],
    },
    {
        "name": "Cura Desafiadora (Keenn)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/magic/life/heart-cross-strong-flame-purple-orange.webp",
        "tipo": "concedido", "execucao": "passiva", "custo": 2,
        "source": f"{SRC_BASE}, p. 13",
        "desc": "<p><strong>Poder Concedido — Keenn.</strong> Quando lança uma magia de cura, você pode gastar <strong>+2 PM</strong> para que isso não viole suas Obrigações & Restrições de Keenn.</p>",
        "effects": [],
    },
    {
        "name": "Desprezar Cura (Keenn)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/skills/melee/strike-axe-blood-red.webp",
        "tipo": "concedido", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 13",
        "desc": "<p><strong>Poder Concedido — Keenn.</strong> Você recebe <strong>+2 em testes de ataque e rolagens de dano com armas e redução de dano 2</strong> (+1 em cada por patamar além de iniciante). Entretanto, você não recupera PV por nenhum efeito, exceto descanso.</p>",
        "effects": [
            ef_passivo("Desprezar Cura (RD 2)", [ch("system.tracos.resistencias.dano.value", "2")]),
            ef_onuse("Desprezar Cura (+2 ataque e dano com armas)", [ch("ataque", "+2"), ch("dano", "+2")], types=["attack"], automatic=True),
        ],
    },
    {
        "name": "Sede de Batalha (Keenn)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/skills/wounds/blood-spurt-spray-red.webp",
        "tipo": "concedido", "execucao": "passiva", "custo": 0,
        "source": f"{SRC_BASE}, p. 13",
        "desc": "<p><strong>Poder Concedido — Keenn.</strong> Se estiver em combate real, você ganha <strong>1 PM temporário</strong> no início de cada um de seus turnos (máximo por cena igual ao seu nível).</p>",
        "effects": [],
    },
    {
        "name": "Arma de Morte (Ragnar)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/magic/unholy/strike-weapon-blood-crimson.webp",
        "tipo": "concedido", "execucao": "livre", "custo": 1,
        "source": f"{SRC_BASE}, p. 13",
        "desc": "<p><strong>Poder Concedido — Ragnar.</strong> Você pode gastar 1 PM para imbuir uma arma empunhada com energia sombria até o fim da cena: ela causa <strong>+2 pontos de dano de trevas</strong>. Sempre que reduzir um inimigo a 0 PV ou menos com ela, esse bônus aumenta em +1 (até o limite de sua Força).</p>",
        "effects": [ef_onuse("Arma de Morte (+2 dano de trevas)", [ch("dano", "+2")], custo="1", types=["attack"], duration_scene=True)],
    },
    {
        "name": "Toque da Ruína (Ragnar)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/magic/death/hand-withered-gray.webp",
        "tipo": "concedido", "execucao": "padrao", "custo": 1,
        "source": f"{SRC_BASE}, p. 13",
        "desc": "<p><strong>Poder Concedido — Ragnar.</strong> Gaste uma ação padrão e 1 PM para causar <strong>2d12 pontos de dano de trevas</strong> em uma criatura ou objeto em alcance de toque (Fort CD Sab reduz à metade). Um alvo reduzido a 0 PV ou menos vira pó e você recebe PV temporários iguais ao dano causado. Você pode aprender <em>Desintegrar</em> como magia divina (–1 PM se já conhecer).</p>",
        "effects": [],
    },
    {
        "name": "Legião Tapistana (Tauron)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/equipment/shield/tower-steel-gold.webp",
        "tipo": "concedido", "execucao": "completa", "custo": 2,
        "source": f"{SRC_BASE}, p. 14",
        "desc": "<p><strong>Poder Concedido — Tauron.</strong> Gaste uma ação completa e 2 PM para invocar <strong>1d4+1 legionários</strong> em alcance curto (deslocamento 6m, For 3, Des 0, Defesa 19, 1 PV). Cada legionário fornece <strong>+2 cumulativo na Defesa</strong> de um aliado adjacente (desaparece quando um ataque contra o protegido erra ou ao fim da cena).</p>",
        "effects": [],
    },
    {
        "name": "Músculos Divinos (Tauron)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/magic/control/buff-strength-muscle-damage.webp",
        "tipo": "concedido", "execucao": "livre", "custo": 1,
        "source": f"{SRC_BASE}, p. 14",
        "desc": "<p><strong>Poder Concedido — Tauron.</strong> Você pode gastar 1 PM para receber <strong>+2 em Força</strong> por uma rodada.</p>",
        "effects": [ef_onuse("Músculos Divinos (+2 Força, 1 rodada)", [ch("system.atributos.for.bonus", "+2")], custo="1", types=["self"])],
    },
    {
        "name": "Proteger os Fracos (Tauron)",
        "folder": "05. Panteão Clássico — Poderes Concedidos",
        "img": "icons/magic/defensive/shield-barrier-glowing-triangle-gold.webp",
        "tipo": "concedido", "execucao": "livre", "custo": 2,
        "source": f"{SRC_BASE}, p. 14",
        "desc": "<p><strong>Poder Concedido — Tauron.</strong> Você pode gastar 2 PM para fornecer <strong>+2 na Defesa e em testes de resistência</strong> de um aliado em alcance curto até o fim da cena (ou até usar novamente em outro aliado).</p>",
        "effects": [ef_onuse("Proteger os Fracos (+2 Defesa/Resistências)", [ch("system.attributes.defesa.bonus", "+2")], custo="2", types=["self"], duration_scene=True)],
    },
]
