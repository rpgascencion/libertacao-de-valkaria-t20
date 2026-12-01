#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compilador completo dos 5 compêndios LevelDB (Foundry VTT v13/v14 · Tormenta20 1.5+)
para o módulo `libertacao-de-valkaria-t20` (Jornada Heroica: A Libertação de Valkaria).
"""
import os, sys, re, json, math, copy, html, hashlib, shutil, unicodedata
from PIL import Image

REPO = "/home/antigravity/rpgascencion/libertacao-de-valkaria-t20"
SCRATCH_LV = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/a3cd2ffa-0bf3-4048-bca4-a3606c1b8a9d/scratch/lv"
MOD_ID = "libertacao-de-valkaria-t20"
MOD_PREFIX = f"modules/{MOD_ID}"

sys.path.insert(0, os.path.join(REPO, "tools"))
import ldb
from data_itens import ARMAS_ESPECIAIS, EQUIPAMENTOS_ESPECIAIS, PODERES

ALNUM = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

def det_id(seed: str) -> str:
    h = hashlib.sha256(seed.encode("utf-8")).digest()
    return "".join(ALNUM[b % 62] for b in h[:16])

def norm_key(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s.lower()).strip()

def write_leveldb_pack(folder_path: str, kv_pairs: list):
    if os.path.exists(folder_path):
        shutil.rmtree(folder_path)
    os.makedirs(folder_path, exist_ok=True)
    kv_sorted = sorted(kv_pairs, key=lambda x: x[0])
    ldb.write_log(os.path.join(folder_path, "000003.log"), kv_sorted, seq=1)
    ref_manifest = "/home/antigravity/rpgascencion/Reliquias-do-Apocalipse/packs/reliquias/MANIFEST-000002"
    if os.path.exists(ref_manifest):
        shutil.copyfile(ref_manifest, os.path.join(folder_path, "MANIFEST-000002"))
    else:
        open(os.path.join(folder_path, "MANIFEST-000002"), "wb").write(b"")
    open(os.path.join(folder_path, "CURRENT"), "w").write("MANIFEST-000002\n")
    open(os.path.join(folder_path, "LOCK"), "wb").write(b"")

def make_folder_doc(seed: str, name: str, doc_type: str, sort: int, color: str):
    return {
        "_id": det_id(f"lv:folder:{doc_type}:{seed}"),
        "name": name,
        "type": doc_type,
        "folder": None,
        "sorting": "m",
        "sort": sort,
        "color": color,
        "flags": {},
        "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
    }

SKILL_ATTR = {
    "acro": "des", "ades": "car", "atle": "for", "atua": "car", "cava": "des",
    "conh": "int", "cura": "sab", "dipl": "car", "enga": "car", "fort": "con",
    "furt": "des", "guer": "int", "inic": "des", "inti": "car", "intu": "sab",
    "inve": "int", "joga": "car", "ladi": "des", "luta": "for", "mist": "int",
    "nobr": "int", "perc": "sab", "pilo": "des", "pont": "des", "refl": "des",
    "reli": "sab", "sobr": "sab", "vont": "sab",
}
SKILL_NAME_MAP = {
    "acrobacia": "acro", "adestramento": "ades", "atletismo": "atle",
    "atuacao": "atua", "cavalgar": "cava", "conhecimento": "conh",
    "cura": "cura", "diplomacia": "dipl", "enganacao": "enga",
    "fortitude": "fort", "furtividade": "furt", "guerra": "guer",
    "iniciativa": "inic", "intimidacao": "inti", "intuicao": "intu",
    "investigacao": "inve", "jogatina": "joga", "ladinagem": "ladi",
    "luta": "luta", "misticismo": "mist", "nobreza": "nobr",
    "percepcao": "perc", "pilotagem": "pilo", "pontaria": "pont",
    "reflexos": "refl", "religiao": "reli", "sobrevivencia": "sobr",
    "vontade": "vont",
}
DMG_TYPES = {
    "acido": "acido", "corte": "corte", "eletricidade": "eletricidade",
    "essencia": "essencia", "fogo": "fogo", "frio": "frio",
    "impacto": "impacto", "luz": "luz", "psiquico": "psiquico",
    "perfuracao": "perfuracao", "trevas": "trevas",
}
SIZE_MAP = {
    "minusculo": ("min", 1), "pequeno": ("peq", 1), "medio": ("med", 1),
    "grande": ("gra", 2), "enorme": ("eno", 3), "colossal": ("col", 6),
}
TYPE_MAP = {
    "humanoide": "hum", "monstro": "mon", "espirito": "esp",
    "construto": "con", "animal": "ani", "morto-vivo": "mor",
}

def nd_to_num(nd_str: str) -> float:
    s = str(nd_str).strip().lower()
    if s == "1/4": return 0.25
    if s == "1/2": return 0.5
    if s.startswith("s"): return 20.0
    return float(s)

def default_pericias(nd_num: float, atrib_map: dict):
    lvl = max(1, int(math.floor(nd_num)))
    half_nd = lvl // 2
    per = {}
    for k, at in SKILL_ATTR.items():
        base_val = half_nd + (atrib_map.get(at) or 0)
        per[k] = {
            "value": base_val, "atributo": at, "treinado": 0, "st": False,
            "pda": False, "size": False, "outros": 0, "condi": 0,
            "bonus": [], "custom": False, "label": "", "nome": "",
        }
    return per, half_nd

def set_skill(per, key, target, half_nd, atrib_map):
    if key not in per: return
    at_val = atrib_map.get(SKILL_ATTR[key]) or 0
    per[key]["outros"] = target - half_nd - at_val
    per[key]["value"] = target
    per[key]["treinado"] = 0

def parse_attacks(text: str, actor_id: str):
    """Extrai ataques de 'Corpo a Corpo' e 'À Distância' como itens 'arma' roláveis."""
    items = []
    # Match lines starting with Corpo a Corpo / À Distância up to next known section or sentence end
    for label, prop in [("Corpo a Corpo", "corpo-a-corpo"), ("À Distância", "distancia")]:
        m = re.search(rf'{label}\s+([^\n]+(?:\n(?![A-ZÁÉÍÓÚÂÊÔÃÕ][a-zà-ú]+\s+(?:\(|[+\-–]|\d)|For\s|Pontos\s|Deslocamento|Corpo a Corpo|À Distância|Magias|Perícias|Equipamento|Tesouro)[^\n]+)*)', text)
        if not m:
            continue
        line = re.sub(r'\s+', ' ', m.group(1)).strip()
        if "Veja Guardião" in line:
            continue
        # Split multiple attacks separated by ' e ' or ', ' or ' ou ' before a name + +N
        # Find all patterns: Name (xN)? +ATK (DMG...)
        atk_pat = re.compile(
            r'([A-ZÁÉÍÓÚÂÊÔÃÕa-zà-ú0-9\-\s’\']+?)(?:\s+x(\d+))?\s*\+\s*(\d+)\s*\(([^)]+)\)'
        )
        for idx, am in enumerate(atk_pat.finditer(line)):
            aname = am.group(1).strip(" ,.;e")
            aname = re.sub(r'^(?:e|ou|duas|dois|três|quatro|seis|oito)\s+', '', aname, flags=re.I).strip()
            if not aname:
                aname = "Ataque"
            mult = am.group(2)
            atk_bonus = int(am.group(3))
            inner = am.group(4).strip()
            if mult:
                aname = f"{aname} (x{mult})"
            # Parse dice, crit, damage type, extra damage
            dm = re.search(r'(\d+d\d+(?:\s*[+\-–]\s*\d+)?)', inner)
            dano_base = dm.group(1).replace("–", "-").replace(" ", "") if dm else "1d6"
            cm = re.search(r'\b(1\d|20)(?:/x(\d))?\b', inner)
            cx = re.search(r'\bx(\d)\b', inner)
            crit_m = int(cm.group(1)) if cm else 20
            crit_x = int(cm.group(2)) if (cm and cm.group(2)) else (int(cx.group(1)) if cx else 2)
            dtype = "impacto"
            for dk, dv in DMG_TYPES.items():
                if dk in norm_key(inner):
                    dtype = dv
                    break
            dano_parts = [[dano_base, dtype, "0"]]
            exm = re.search(r'mais\s+(\d+d\d+(?:\+\d+)?)\s*(?:pontos\s+de\s+dano\s+de\s+)?([a-zà-ú]+)?', inner, re.I)
            if exm:
                ex_type = DMG_TYPES.get(norm_key(exm.group(2) or ""), "essencia")
                dano_parts.append([exm.group(1), ex_type, "0"])

            iid = det_id(f"lv:atk:{actor_id}:{prop}:{idx}:{aname}")
            items.append({
                "_id": iid,
                "name": aname[:70],
                "type": "arma",
                "img": "icons/skills/melee/strike-sword-steel-yellow.webp" if prop == "corpo-a-corpo" else "icons/weapons/bows/shortbow-recurve-yellow.webp",
                "system": {
                    "description": {"value": f"<p><strong>{label}:</strong> {html.escape(am.group(0).strip())}</p>", "unidentified": ""},
                    "source": "Libertação de Valkaria",
                    "equipado": 1, "equipado2": {"slot": 0, "type": "hand"},
                    "carregado": True, "peso": 0, "espacos": 0, "qtd": 1, "preco": 0,
                    "ataqueBonus": str(atk_bonus),
                    "dano": dano_base,
                    "tipoUso": "sim",
                    "proficiencia": "simples", "proposito": prop, "empunhadura": "uma",
                    "alcance": "curto" if prop == "corpo-a-corpo" else "medio",
                    "criticoM": crit_m, "criticoX": crit_x,
                    "rolls": [
                        {"name": "Ataque", "key": "ataque0", "type": "ataque", "parts": [["1d20", "", ""], ["", "", ""], [str(atk_bonus), "", ""]], "versatil": ""},
                        {"name": "Dano", "key": "dano1", "type": "dano", "parts": dano_parts, "versatil": ""},
                    ],
                },
                "effects": [],
                "flags": {},
            })
    return items

def parse_abilities_and_spells(text: str, actor_id: str, extra_notes: str = ""):
    """Extrai habilidades especiais e magias da ficha como itens 'poder'."""
    items = []
    # Slice between Deslocamento/Corpo a Corpo/À Distância and For ...
    m_start = re.search(r'Deslocamento\s+[^\n]+', text)
    m_end = re.search(r'\n\s*For\s+[+\-–−—\d]', text)
    if not m_start or not m_end or m_end.start() <= m_start.end():
        return items
    mid = text[m_start.end():m_end.start()].strip()
    # Remove Pontos de Mana / Corpo a Corpo / À Distância lines at top of mid
    lines = mid.splitlines()
    blocks = []
    cur_title = None
    cur_body = []

    def flush():
        if cur_title and cur_body:
            body_txt = re.sub(r'\s+', ' ', " ".join(cur_body)).strip()
            blocks.append((cur_title.strip(), body_txt))

    for l in lines:
        s = l.strip()
        if not s: continue
        if re.match(r'^(Pontos de Mana|Corpo a Corpo|À Distância)\b', s):
            flush(); cur_title = None; cur_body = []
            continue
        # Bullet spell/sub-item: "• Nome (Execução, X PM) Desc..."
        mb = re.match(r'^[•●]\s*([A-ZÁÉÍÓÚÂÊÔÃÕ][^.(]{2,55}(?:\([^)]+\))?)\s{2,}(.+)$', s)
        if not mb:
            mb = re.match(r'^[•●]\s*([A-ZÁÉÍÓÚÂÊÔÃÕ][^(]{2,45}\([^)]+\))\.?\s+(.+)$', s)
        if mb:
            flush()
            cur_title = mb.group(1).strip(" .")
            cur_body = [mb.group(2).strip()]
            continue
        # Main ability: "Nome da Habilidade (Padrão, 2 PM)   Descrição..." or "Nome   Descrição"
        ma = re.match(r'^([A-ZÁÉÍÓÚÂÊÔÃÕ“"][A-Za-zÀ-ú0-9\s\-’\'“”!?…]{2,52}(?:\([^)]+\))?)\s{2,}(.+)$', s)
        if ma and not re.match(r'^(?:Se |Quando |Uma |Um |O |A |Os |As |Cada |Para |Em |No |Na |Ao |Com |Por |Ela |Ele |Eles |Elas )', ma.group(1)):
            flush()
            cur_title = ma.group(1).strip(" .")
            cur_body = [ma.group(2).strip()]
            continue
        if cur_title:
            cur_body.append(s)
    flush()

    for idx, (title, body) in enumerate(blocks):
        exec_v = "passiva"
        custo_v = 0
        tl = title.lower()
        if "padrão" in tl or "padrao" in tl: exec_v = "padrao"
        elif "movimento" in tl: exec_v = "movimento"
        elif "completa" in tl: exec_v = "completa"
        elif "reação" in tl or "reacao" in tl: exec_v = "reacao"
        elif "livre" in tl: exec_v = "livre"
        mc = re.search(r'(\d+)\s*PM', title, re.I)
        if mc: custo_v = int(mc.group(1))
        clean_title = re.sub(r'\s*\([^)]+\)\s*$', '', title).strip()
        iid = det_id(f"lv:hab:{actor_id}:{idx}:{clean_title}")
        items.append({
            "_id": iid,
            "name": clean_title[:75],
            "type": "poder",
            "img": "icons/svg/book.svg",
            "system": {
                "description": {"value": f"<p><strong>{html.escape(title)}</strong></p><p>{html.escape(body)}</p>", "unidentified": ""},
                "source": "Libertação de Valkaria",
                "tipo": "ability",
                "ativacao": {"execucao": exec_v, "custo": custo_v, "qtd": "", "condicao": "", "special": ""},
                "duracao": {"value": 0, "units": "", "special": ""},
                "alcance": "", "alvo": "", "area": "", "efeito": "",
                "resistencia": {"txt": "", "pericia": "", "atributo": "", "bonus": 0},
                "rolls": [],
            },
            "effects": [],
            "flags": {},
        })

    if extra_notes:
        iid = det_id(f"lv:hab:{actor_id}:replicas")
        paras = "".join(f"<p>{html.escape(p.strip())}</p>" for p in re.split(r'\n(?=\d+\)\s)', extra_notes) if p.strip())
        items.append({
            "_id": iid,
            "name": "Tabela das 20 Réplicas de Guardiões (1d20)",
            "type": "poder",
            "img": "icons/magic/control/silhouette-hold-change-blue.webp",
            "system": {
                "description": {"value": paras, "unidentified": ""},
                "source": "Libertação de Valkaria, p. 178–179",
                "tipo": "ability",
                "ativacao": {"execucao": "passiva", "custo": 0, "qtd": "", "condicao": "", "special": ""},
                "duracao": {"value": 0, "units": "", "special": ""},
                "alcance": "", "alvo": "", "area": "", "efeito": "",
                "resistencia": {"txt": "", "pericia": "", "atributo": "", "bonus": 0},
                "rolls": [],
            },
            "effects": [],
            "flags": {},
        })
    return items

def parse_movement(text: str):
    mov = {"walk": 9, "burrow": 0, "climb": 0, "fly": 0, "swim": 0, "hover": False, "unit": "m"}
    m = re.search(r'Deslocamento\s+([^\n]+)', text)
    if not m: return mov
    s = m.group(1).lower()
    mw = re.match(r'\s*(\d+)\s*m', s)
    if mw: mov["walk"] = int(mw.group(1))
    else: mov["walk"] = 0
    for k, pat in [("fly", r'voo\s+(\d+)\s*m'), ("swim", r'nata[çc][ãa]o\s+(\d+)\s*m'),
                   ("climb", r'escalada\s+(\d+)\s*m'), ("burrow", r'escava[çc][ãa]o\s+(\d+)\s*m')]:
        mm = re.search(pat, s)
        if mm: mov[k] = int(mm.group(1))
    return mov

def parse_senses_and_res(text: str):
    senses = []
    for sn in ["visão no escuro", "visão na penumbra", "faro", "percepção às cegas", "visão verdadeira", "sentido sísmico"]:
        if sn in text.lower():
            senses.append(sn)
    # Defesa line extras
    m_def_line = re.search(r'Defesa\s+\d+[^\n]+(?:\n(?!Pontos de Vida)[^\n]+)?', text)
    dline = re.sub(r'\s+', ' ', m_def_line.group(0)) if m_def_line else ""
    rd_val = 0
    m_rd = re.search(r'redução de dano\s+(\d+)', dline, re.I)
    if m_rd: rd_val = int(m_rd.group(1))
    return senses, rd_val, dline

def build_creature_actor(c: dict, folder_id: str, token_path: str):
    aid = det_id(f"lv:actor:{c['name']}")
    tl_norm = norm_key(c["type_line"])
    tipo = "mon"
    for k, v in TYPE_MAP.items():
        if k in tl_norm:
            tipo = v; break
    tam, grid_sz = "med", 1
    for k, (tc, gs) in SIZE_MAP.items():
        if k in tl_norm:
            tam, grid_sz = tc, gs; break

    nd_num = nd_to_num(c["nd"])
    atrib_raw = c["attrs"]
    atributos = {}
    for k in ("for", "des", "con", "int", "sab", "car"):
        v = atrib_raw.get(k)
        atributos[k] = {"value": v if v is not None else 0, "base": v if v is not None else 0, "bonus": 0, "racial": 0}

    per, half_nd = default_pericias(nd_num, atrib_raw)
    set_skill(per, "inic", c["ini"], half_nd, atrib_raw)
    set_skill(per, "perc", c["per"], half_nd, atrib_raw)
    set_skill(per, "fort", c["fort"], half_nd, atrib_raw)
    set_skill(per, "refl", c["ref"], half_nd, atrib_raw)
    set_skill(per, "vont", c["von"], half_nd, atrib_raw)

    # Extra Perícias line
    mp = re.search(r'Per[íi]cias\.?\s+([^\n]+(?:\n(?!Equipamento|Tesouro)[^\n]+)*)', c["raw"])
    if mp:
        pline = re.sub(r'\s+', ' ', mp.group(1))
        if "todas +" in pline.lower():
            mt = re.search(r'todas\s*\+(\d+)', pline, re.I)
            if mt:
                val = int(mt.group(1))
                for sk in per:
                    set_skill(per, sk, val, half_nd, atrib_raw)
        else:
            for sm in re.finditer(r'([A-Za-zÀ-ú\-]+)\s*([+\-–]\d+)', pline):
                sk_key = SKILL_NAME_MAP.get(norm_key(sm.group(1)))
                if sk_key:
                    set_skill(per, sk_key, int(sm.group(2).replace("–", "-")), half_nd, atrib_raw)

    senses, rd_val, def_line = parse_senses_and_res(c["raw"])
    mov = parse_movement(c["raw"])
    eq_m = re.search(r'Equipamento\s+(.+?)(?=Tesouro|$)', c["raw"], re.S)
    tes_m = re.search(r'Tesouro\s+([^\n]+)', c["raw"])
    equip_txt = re.sub(r'\s+', ' ', eq_m.group(1)).strip() if eq_m else ""
    tes_txt = tes_m.group(1).strip() if tes_m else "Nenhum."

    embedded_items = parse_attacks(c["raw"], aid) + parse_abilities_and_spells(c["raw"], aid, c.get("extra_notes", ""))

    bio_html = (
        f"<p><strong>Fonte:</strong> Libertação de Valkaria, p. {c['book_page']} · <strong>{html.escape(c['type_line'])}</strong> · <strong>ND {c['nd']}</strong></p>"
        f"<p><strong>Defesas e Traços:</strong> {html.escape(def_line)}</p>"
        + (f"<p><strong>Equipamento:</strong> {html.escape(equip_txt)}</p>" if equip_txt else "")
        + f"<p><strong>Tesouro:</strong> {html.escape(tes_txt)}</p>"
        + f"<hr /><pre style='white-space:pre-wrap;font-family:inherit;font-size:0.92em'>{html.escape(c['raw'])}</pre>"
    )

    disp = 1 if c["name"] == "Hennd Kalamar" else -1
    return {
        "_id": aid,
        "name": c["name"],
        "type": "npc",
        "img": token_path,
        "folder": folder_id,
        "sort": 10000,
        "system": {
            "atributos": atributos,
            "attributes": {
                "pv": {"value": c["pv"], "min": -50, "max": c["pv"], "temp": 0},
                "pm": {"value": c["pm"], "min": 0, "max": c["pm"], "temp": 0},
                "defesa": {"base": c["defesa"], "bonus": [], "value": c["defesa"], "condi": 0, "pda": 0},
                "nd": str(c["nd"]),
                "movement": mov,
                "sentidos": {"value": senses, "custom": ""},
                "conjuracao": "car",
                "cd": 10 + int(nd_num),
                "nivel": {"value": max(1, int(math.floor(nd_num)))},
            },
            "detalhes": {
                "biografia": {"value": bio_html, "public": ""},
                "tipo": tipo,
                "raca": c["type_line"],
                "papel": "solo",
                "nd": str(c["nd"]),
                "tesouro": tes_txt,
                "equipamento": equip_txt,
                "resistencias": def_line,
                "source": f"Libertação de Valkaria, p. {c['book_page']}",
            },
            "tracos": {
                "tamanho": tam,
                "resistencias": {
                    "dano": {"value": rd_val, "imunidade": False, "vulnerabilidade": False},
                },
            },
            "pericias": per,
            "dinheiro": {"tc": 0, "tp": 0, "to": 0},
        },
        "prototypeToken": {
            "name": c["name"],
            "displayName": 20,
            "actorLink": False,
            "width": grid_sz,
            "height": grid_sz,
            "texture": {"src": token_path, "scaleX": 1, "scaleY": 1},
            "disposition": disp,
            "displayBars": 40,
            "bar1": {"attribute": "attributes.pv"},
            "bar2": {"attribute": "attributes.pm"},
        },
        "items": embedded_items,
        "effects": [],
        "flags": {MOD_ID: {"folderName": c["folder"], "nd": str(c["nd"])}},
        "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
    }

def build_candehssa_npc(npc: dict, folder_id: str, token_path: str, sort_v: int):
    aid = det_id(f"lv:npc:candehssa:{npc['name']}")
    raw = npc["raw"]
    # Format paragraphs cleanly
    paras = [p.strip() for p in re.split(r'\n(?=[A-ZÁÉÍÓÚÂÊÔÃÕ])', raw) if p.strip()]
    bio_html = f"<p><strong>Morador de Candeh'ssa — Refúgio dos Heróis</strong> (Libertação de Valkaria, p. 35–45)</p>"
    for p in paras:
        p_clean = re.sub(r'\s+', ' ', p)
        p_clean = re.sub(r'^(Última Demanda\.|Benefícios de Afinidade|Cordial \(1 a 3 PA\)\.|Leal \(4 a 6 PA\)\.|Íntimo \(7 PA\)\.)', r'<strong>\1</strong>', p_clean)
        bio_html += f"<p>{p_clean}</p>"

    atrib_zero = {k: {"value": 0, "base": 0, "bonus": 0, "racial": 0} for k in ("for","des","con","int","sab","car")}
    per, _ = default_pericias(1, {k: 0 for k in ("for","des","con","int","sab","car")})
    return {
        "_id": aid,
        "name": f"{npc['name']} (Candeh'ssa)",
        "type": "npc",
        "img": token_path,
        "folder": folder_id,
        "sort": sort_v,
        "system": {
            "atributos": atrib_zero,
            "attributes": {
                "pv": {"value": 20, "min": 0, "max": 20, "temp": 0},
                "pm": {"value": 0, "min": 0, "max": 0, "temp": 0},
                "defesa": {"base": 10, "bonus": [], "value": 10, "condi": 0, "pda": 0},
                "nd": "0",
                "movement": {"walk": 9, "burrow": 0, "climb": 0, "fly": 0, "swim": 0, "hover": False, "unit": "m"},
                "sentidos": {"value": [], "custom": ""},
                "nivel": {"value": 1},
            },
            "detalhes": {
                "biografia": {"value": bio_html, "public": bio_html},
                "tipo": "hum", "raca": "Habitante de Candeh'ssa", "papel": "especial",
                "nd": "0", "tesouro": "Nenhum", "source": "Libertação de Valkaria, p. 35–45",
            },
            "tracos": {"tamanho": "med", "resistencias": {"dano": {"value": 0, "imunidade": False, "vulnerabilidade": False}}},
            "pericias": per,
            "dinheiro": {"tc": 0, "tp": 0, "to": 0},
        },
        "prototypeToken": {
            "name": npc["name"],
            "displayName": 30,
            "actorLink": True,
            "width": 1, "height": 1,
            "texture": {"src": token_path, "scaleX": 1, "scaleY": 1},
            "disposition": 1,
            "displayBars": 0,
            "bar1": {"attribute": "attributes.pv"},
            "bar2": {"attribute": "attributes.pm"},
        },
        "items": [],
        "effects": [],
        "flags": {MOD_ID: {"folderName": "00. Candeh'ssa — NPCs de Interesse", "candehssa": True}},
        "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
    }

def build_hazard_procurar_covil(folder_id: str, token_path: str):
    aid = det_id("lv:hazard:procurar-covil")
    return {
        "_id": aid,
        "name": "Procurar Covil (Perigo Complexo — ND 1)",
        "type": "hazard",
        "img": token_path,
        "folder": folder_id,
        "sort": 5000,
        "system": {
            "attributes": {"nd": "1"},
            "detalhes": {
                "source": "Libertação de Valkaria, p. 19",
                "objetivo": "Encontrar a entrada do covil sszzaazita no Monte Palidor.",
                "efeito": "O grupo deve acumular 5 sucessos na ação Vasculhar. Para cada falha, cada personagem perde 1d6 PV ou 1 PM (à escolha do jogador), representando cansaço, espinhos, ataques de criaturas ou armadilhas.",
                "acoes": (
                    "<p><strong>Vasculhar (Investigação, Percepção ou Sobrevivência, CD 15):</strong> Os personagens vasculham a área em busca de pistas do covil. Se Hillard estiver acompanhando o grupo, fornece +2 nos testes desta ação. Outras perícias justificadas podem ser usadas uma única vez na cena.</p>"
                    "<p><strong>Proteger (Luta ou Pontaria, CD 15):</strong> Afasta perigos ou alivia o fardo dos colegas. Se passar, na próxima falha em Vasculhar escolhe 1 personagem para não perder PV/PM (+1 personagem para cada 5 pontos acima da CD).</p>"
                ),
                "biografia": {"value": "<p><strong>Perigo Complexo (ND 1) — Prólogo: A Busca por Hennd Kalamar (p. 19).</strong></p><p>Ao acumular 5 sucessos em Vasculhar, os heróis encontram a caverna com a discreta serpente entalhada na entrada.</p>"},
            },
        },
        "prototypeToken": {
            "name": "Procurar Covil",
            "displayName": 20, "actorLink": False, "width": 1, "height": 1,
            "texture": {"src": token_path, "scaleX": 1, "scaleY": 1},
            "disposition": 0, "displayBars": 0,
        },
        "items": [], "effects": [],
        "flags": {MOD_ID: {"folderName": "00. Prólogo — Busca por Hennd Kalamar", "nd": "1"}},
        "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
    }

# =============================================================================
# PACK 1: AMEACAS (Actor)
# =============================================================================
def build_ameacas_pack():
    with open(os.path.join(SCRATCH_LV, "parsed_creatures.json"), "r", encoding="utf-8") as f:
        creatures = json.load(f)
    with open(os.path.join(SCRATCH_LV, "parsed_candehssa_npcs.json"), "r", encoding="utf-8") as f:
        npcs = json.load(f)
    with open(os.path.join(SCRATCH_LV, "token_manifest.json"), "r", encoding="utf-8") as f:
        toks = json.load(f)

    folder_names = [
        ("00. Candeh'ssa — NPCs de Interesse", "#b58b35"),
        ("00. Prólogo — Busca por Hennd Kalamar", "#4a6b48"),
        ("01. Desafio de Allihanna", "#2f7a3e"),
        ("02. Desafio de Ragnar", "#6b2424"),
        ("03. Desafio de Glórienn", "#6d4c8c"),
        ("04. Desafio de Lena", "#4d9e6a"),
        ("05. Desafio de Hyninn", "#9c6d2c"),
        ("06. Desafio de Marah", "#b85c8a"),
        ("07. Desafio de Tenebra", "#322e47"),
        ("08. Desafio de Azgher", "#c28b22"),
        ("09. Desafio de Tauron", "#8f3b26"),
        ("10. Desafio de Tanna-Toh", "#4b698a"),
        ("11. Desafio de Lin-Wu", "#386b6b"),
        ("12. Desafio de Wynna", "#7d3c8c"),
        ("13. Desafio de Oceano", "#26618c"),
        ("14. Desafio de Thyatis", "#bf491f"),
        ("15. Desafio de Sszzaas", "#3f6e33"),
        ("16. Desafio de Keenn", "#8a1b1b"),
        ("17. Desafio de Megalokk", "#6e4226"),
        ("18. Desafio de Nimb", "#7c4d9e"),
        ("19. Desafio de Khalmyr", "#3d5a80"),
        ("20. Desafio de Valkaria", "#a32645"),
    ]
    kv = []
    fmap = {}
    for idx, (fname, col) in enumerate(folder_names):
        fdoc = make_folder_doc(fname, fname, "Actor", (idx + 1) * 10000, col)
        fmap[fname] = fdoc["_id"]
        kv.append((f"!folders!{fdoc['_id']}", json.dumps(fdoc, ensure_ascii=False)))

    actors_out = []
    # 1. Candeh'ssa NPCs (29)
    for i, npc in enumerate(npcs):
        doc = build_candehssa_npc(npc, fmap["00. Candeh'ssa — NPCs de Interesse"], toks[npc["name"]], (i + 1) * 1000)
        actors_out.append(doc)
    # 2. Complex Hazard (1)
    haz = build_hazard_procurar_covil(fmap["00. Prólogo — Busca por Hennd Kalamar"], toks["Procurar Covil (Perigo Complexo)"])
    actors_out.append(haz)
    # 3. Creatures (67)
    for c in creatures:
        doc = build_creature_actor(c, fmap[c["folder"]], toks[c["name"]])
        actors_out.append(doc)

    # Write LevelDB with proper sublevels (!actors!, !actors.items!, !actors.effects!)
    for a in actors_out:
        aid = a["_id"]
        a_db = copy.deepcopy(a)
        item_ids = []
        for it in a.get("items", []):
            iid = it["_id"]
            item_ids.append(iid)
            it_db = copy.deepcopy(it)
            it_db["effects"] = []
            kv.append((f"!actors.items!{aid}.{iid}", json.dumps(it_db, ensure_ascii=False)))
        a_db["items"] = item_ids
        a_db["effects"] = []
        kv.append((f"!actors!{aid}", json.dumps(a_db, ensure_ascii=False)))

    write_leveldb_pack(os.path.join(REPO, "packs", "ameacas"), kv)
    return actors_out

# =============================================================================
# PACK 2: ITENS (Item)
# =============================================================================
def attach_effect_ids(item_id: str, effects_list: list):
    out = []
    for idx, ef in enumerate(effects_list):
        e = copy.deepcopy(ef)
        e["_id"] = det_id(f"lv:eff:{item_id}:{idx}:{e['name']}")
        out.append(e)
    return out

def build_itens_pack():
    folders_spec = [
        ("01. Artefatos e Recompensas", "#b8860b"),
        ("02. Distinção — Andarilho do Horizonte", "#2e7d5e"),
        ("03. Distinção — Cavaleiro Libertador", "#a32645"),
        ("04. Origem — Criação dos Deuses", "#6d4c8c"),
        ("05. Panteão Clássico — Poderes Concedidos", "#8c3b2b"),
    ]
    kv = []
    fmap = {}
    for idx, (fn, col) in enumerate(folders_spec):
        fdoc = make_folder_doc(fn, fn, "Item", (idx + 1) * 10000, col)
        fmap[fn] = fdoc["_id"]
        kv.append((f"!folders!{fdoc['_id']}", json.dumps(fdoc, ensure_ascii=False)))

    items_out = []

    for idx, w in enumerate(ARMAS_ESPECIAIS):
        iid = det_id("lv:arma:" + w["name"])
        dano_parts = [[w["dano"], w["tipoDano"], "0"]]
        if w.get("danoExtra"):
            dano_parts.append([w["danoExtra"], w["tipoDanoExtra"], "0"])
        effs = attach_effect_ids(iid, w.get("effects", []))
        doc = {
            "_id": iid, "name": w["name"], "type": "arma", "img": w["img"],
            "folder": fmap[w["folder"]], "sort": (idx + 1) * 1000,
            "system": {
                "description": {"value": w["desc"], "unidentified": ""},
                "source": w["source"], "equipado": 0, "equipado2": {"slot": 0, "type": "hand"},
                "carregado": True, "espacos": w["espacos"], "qtd": 1, "preco": w["preco"],
                "ataqueBonus": str(w.get("ataqueBonus", 0)), "dano": w["dano"],
                "proficiencia": w["proficiencia"], "proposito": w["proposito"],
                "empunhadura": w["empunhadura"], "alcance": w["alcance"],
                "criticoM": w["criticoM"], "criticoX": w["criticoX"],
                "rolls": [
                    {"name": "Ataque", "key": "ataque0", "type": "ataque", "parts": [["1d20", "", ""], ["luta", "", ""], [str(w.get("ataqueBonus", 0)), "", ""]], "versatil": ""},
                    {"name": "Dano", "key": "dano1", "type": "dano", "parts": dano_parts, "versatil": ""},
                ],
            },
            "effects": effs,
            "flags": {MOD_ID: {"folderName": w["folder"]}},
            "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
        }
        items_out.append(doc)

    for idx, eq in enumerate(EQUIPAMENTOS_ESPECIAIS):
        iid = det_id("lv:equip:" + eq["name"])
        effs = attach_effect_ids(iid, eq.get("effects", []))
        doc = {
            "_id": iid, "name": eq["name"], "type": "equipamento", "img": eq["img"],
            "folder": fmap[eq["folder"]], "sort": 10000 + (idx + 1) * 1000,
            "system": {
                "description": {"value": eq["desc"], "unidentified": ""},
                "source": eq["source"], "equipado": False, "carregado": True,
                "espacos": eq["espacos"], "qtd": 1, "preco": eq["preco"],
                "tipo": eq["tipo"], "armadura": {"value": 0, "penalidade": 0, "maxAtr": 0},
            },
            "effects": effs,
            "flags": {MOD_ID: {"folderName": eq["folder"]}},
            "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
        }
        items_out.append(doc)

    for idx, p in enumerate(PODERES):
        iid = det_id("lv:poder:" + p["name"])
        effs = attach_effect_ids(iid, p.get("effects", []))
        doc = {
            "_id": iid, "name": p["name"], "type": "poder", "img": p["img"],
            "folder": fmap[p["folder"]], "sort": 20000 + (idx + 1) * 1000,
            "system": {
                "description": {"value": p["desc"], "unidentified": ""},
                "source": p["source"], "tipo": p["tipo"],
                "ativacao": {"execucao": p["execucao"], "custo": p["custo"], "qtd": "", "condicao": "", "special": ""},
                "duracao": {"value": 0, "units": "", "special": ""},
                "alcance": "", "alvo": "", "area": "", "efeito": "",
                "resistencia": {"txt": "", "pericia": "", "atributo": "", "bonus": 0},
                "rolls": [],
            },
            "effects": effs,
            "flags": {MOD_ID: {"folderName": p["folder"]}},
            "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
        }
        items_out.append(doc)

    for it in items_out:
        iid = it["_id"]
        it_db = copy.deepcopy(it)
        ef_ids = []
        for ef in it.get("effects", []):
            ef_ids.append(ef["_id"])
            kv.append((f"!items.effects!{iid}.{ef['_id']}", json.dumps(ef, ensure_ascii=False)))
        it_db["effects"] = ef_ids
        kv.append((f"!items!{iid}", json.dumps(it_db, ensure_ascii=False)))

    write_leveldb_pack(os.path.join(REPO, "packs", "itens"), kv)
    return items_out

# =============================================================================
# PACK 3: CENAS (Scene) — 21 Mapas Limpos (00 Candeh'ssa + 20 Masmorras)
# =============================================================================
SCENE_SPECS = [
    ("00-candehssa",  "00. Candeh'ssa — Refúgio dos Heróis",     "00. Base dos Heróis",          "ato0", 50),
    ("01-allihanna",  "01. Masmorra de Allihanna (Nível 1)",     "01. Patamar Iniciante (1–4)",  "ato1", 50),
    ("02-ragnar",     "02. Masmorra de Ragnar (Nível 2)",        "01. Patamar Iniciante (1–4)",  "ato1", 40),
    ("03-glorienn",   "03. Masmorra de Glórienn (Nível 3)",      "01. Patamar Iniciante (1–4)",  "ato1", 40),
    ("04-lena",       "04. Masmorra de Lena (Nível 4)",          "01. Patamar Iniciante (1–4)",  "ato1", 50),
    ("05-hyninn",     "05. Masmorra de Hyninn (Nível 5)",        "02. Patamar Veterano (5–10)",  "ato2", 40),
    ("06-marah",      "06. Masmorra de Marah (Nível 6)",         "02. Patamar Veterano (5–10)",  "ato2", 50),
    ("07-tenebra",    "07. Masmorra de Tenebra (Nível 7)",       "02. Patamar Veterano (5–10)",  "ato2", 50),
    ("08-azgher",     "08. Masmorra de Azgher (Nível 8)",        "02. Patamar Veterano (5–10)",  "ato2", 50),
    ("09-tauron",     "09. Masmorra de Tauron (Nível 9)",        "02. Patamar Veterano (5–10)",  "ato2", 40),
    ("10-tanna-toh",  "10. Masmorra de Tanna-Toh (Nível 10)",    "02. Patamar Veterano (5–10)",  "ato2", 50),
    ("11-lin-wu",     "11. Masmorra de Lin-Wu (Nível 11)",       "03. Patamar Campeão I (11–14)", "ato3", 40),
    ("12-wynna",      "12. Masmorra de Wynna (Nível 12)",        "03. Patamar Campeão I (11–14)", "ato3", 40),
    ("13-oceano",     "13. Masmorra de Oceano (Nível 13)",       "03. Patamar Campeão I (11–14)", "ato3", 50),
    ("14-thyatis",    "14. Masmorra de Thyatis (Nível 14)",      "03. Patamar Campeão I (11–14)", "ato3", 50),
    ("15-sszzaas",    "15. Masmorra de Sszzaas (Nível 15)",      "04. Patamar Campeão II (15–16)","ato4", 50),
    ("16-keenn",      "16. Masmorra de Keenn (Nível 16)",        "04. Patamar Campeão II (15–16)","ato4", 50),
    ("17-megalokk",   "17. Masmorra de Megalokk (Nível 17)",     "05. Patamar Lenda (17–20)",    "ato5", 50),
    ("18-nimb",       "18. Masmorra de Nimb (Nível 18)",         "05. Patamar Lenda (17–20)",    "ato5", 40),
    ("19-khalmyr",    "19. Masmorra de Khalmyr (Nível 19)",      "05. Patamar Lenda (17–20)",    "ato5", 40),
    ("20-valkaria",   "20. Masmorra de Valkaria (Nível 20)",     "05. Patamar Lenda (17–20)",    "ato5", 50),
]

def build_cenas_pack():
    fcolors = {
        "00. Base dos Heróis": "#b58b35",
        "01. Patamar Iniciante (1–4)": "#2f7a3e",
        "02. Patamar Veterano (5–10)": "#8f3b26",
        "03. Patamar Campeão I (11–14)": "#26618c",
        "04. Patamar Campeão II (15–16)": "#8a1b1b",
        "05. Patamar Lenda (17–20)": "#a32645",
    }
    kv = []
    fmap = {}
    for idx, (fn, col) in enumerate(fcolors.items()):
        fdoc = make_folder_doc(fn, fn, "Scene", (idx + 1) * 10000, col)
        fmap[fn] = fdoc["_id"]
        kv.append((f"!folders!{fdoc['_id']}", json.dumps(fdoc, ensure_ascii=False)))

    scenes_out = []
    for idx, (slug, name, folder_name, ato_key, grid_px) in enumerate(SCENE_SPECS):
        rel = f"assets/maps/{slug}.webp"
        abs_p = os.path.join(REPO, rel)
        assert os.path.exists(abs_p), f"Missing map: {abs_p}"
        with Image.open(abs_p) as im:
            w, h = im.size
        sid = det_id("lv:scene:" + slug)
        src = f"{MOD_PREFIX}/{rel}"
        sdoc = {
            "_id": sid, "name": name, "folder": fmap[folder_name], "sort": (idx + 1) * 10000,
            "active": False, "navigation": slug == "00-candehssa", "navOrder": idx, "navName": name,
            "background": {
                "src": src, "anchorX": 0, "anchorY": 0, "offsetX": 0, "offsetY": 0,
                "fit": "fill", "scaleX": 1, "scaleY": 1, "rotation": 0, "tint": "#ffffff", "alphaThreshold": 0,
            },
            "foreground": None, "foregroundElevation": None,
            "thumb": src, "width": w, "height": h, "padding": 0.08,
            "initial": {"x": None, "y": None, "scale": None},
            "backgroundColor": "#141114",
            "grid": {
                "type": 1, "size": grid_px, "style": "solidLines", "thickness": 1,
                "color": "#000000", "alpha": 0.18 if slug != "00-candehssa" else 0.0,
                "distance": 1.5, "units": "m",
            },
            "tokenVision": slug != "00-candehssa",
            "fog": {"exploration": slug != "00-candehssa", "overlay": None, "colors": {"explored": None, "unexplored": None}},
            "environment": {"darknessLevel": 0, "darknessLock": False, "globalLight": {"enabled": True}},
            "drawings": [], "tokens": [], "lights": [], "notes": [], "sounds": [],
            "templates": [], "tiles": [], "walls": [], "playlist": None, "playlistSound": None,
            "journal": None, "journalEntryPage": None, "weather": "",
            "flags": {MOD_ID: {"ato": ato_key, "slug": slug}},
            "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
        }
        scenes_out.append(sdoc)
        kv.append((f"!scenes!{sid}", json.dumps(sdoc, ensure_ascii=False)))

    write_leveldb_pack(os.path.join(REPO, "packs", "cenas"), kv)
    return scenes_out

# =============================================================================
# PACK 4: DIARIOS (JournalEntry) — 24 Diários Estruturados do Livro Oficial
# =============================================================================
def text_to_html(raw: str) -> str:
    raw = re.sub(r'([A-Za-zÀ-ú])-\n([a-zà-ú])', r'\1\2', raw)
    # Remove isolated page numbers & running headers
    lines = []
    for l in raw.splitlines():
        s = l.strip()
        if re.match(r'^\d{1,3}$', s): continue
        if re.match(r'^(Introdução|20\s+Desafios|Desafio de [A-Za-zÀ-ú\-]+|Apêndice|Recompensas|Candeh’ssa)$', s): continue
        if re.match(r'^ND\s+(\d+(?:/\d+)?|S\+?)$', s): continue
        lines.append(s)
    text = "\n".join(lines)
    # Split into paragraphs by headers or blank/indented breaks
    out = []
    buf = []
    def flush_buf():
        if buf:
            p = re.sub(r'\s+', ' ', " ".join(buf)).strip()
            if p:
                out.append(f"<p>{html.escape(p)}</p>")
            buf.clear()

    for l in lines:
        if not l:
            flush_buf()
            continue
        if re.match(r'^(Área\s+\d|Cena\s+\d|Agrado aos Deuses|Efeito Ambiental|O Desafio|Epílogo|Introdução|Regras Especiais)', l, re.I):
            flush_buf()
            out.append(f"<h3>{html.escape(l)}</h3>")
        else:
            buf.append(l)
    flush_buf()
    return "\n".join(out)

def build_diarios_pack():
    with open(os.path.join(SCRATCH_LV, "libertacao_de_valkaria.txt"), "r", encoding="utf-8") as f:
        full_txt = f.read()
    parts = re.split(r'\n===== PAGE (\d+) =====\n', full_txt)
    pt = {int(parts[i]): parts[i+1] for i in range(1, len(parts), 2)}

    def pages_text(p1, p2):
        return "\n\n".join(pt.get(p, "") for p in range(p1, p2 + 1))

    f_guia = make_folder_doc("diarios:guia", "00. Guia, Prólogo, Candeh'ssa e Epílogo", "JournalEntry", 10000, "#b58b35")
    f_des  = make_folder_doc("diarios:desafios", "01–20. Os 20 Desafios Divinos", "JournalEntry", 20000, "#a32645")
    kv = [
        (f"!folders!{f_guia['_id']}", json.dumps(f_guia, ensure_ascii=False)),
        (f"!folders!{f_des['_id']}", json.dumps(f_des, ensure_ascii=False)),
    ]

    # Exact PDF page spans (PDF page = Book page + 4)
    JOURNAL_SPECS = [
        ("00-guia",      "00. Guia da Campanha e Panteão Clássico",   f_guia["_id"], "ato0", 10, 21,  f"{MOD_PREFIX}/assets/art/cover-valkaria.webp", "Capa Oficial — Jornada Heroica: A Libertação de Valkaria"),
        ("00-prologo",   "00. Prólogo — A Busca por Hennd Kalamar",   f_guia["_id"], "ato0", 22, 27,  f"{MOD_PREFIX}/assets/art/estatua-valkaria.webp", "A Estátua de Valkaria ergue-se sobre a capital do Reinado"),
        ("00-candehssa", "00. Candeh'ssa — Refúgio dos Heróis",       f_guia["_id"], "ato0", 28, 52,  f"{MOD_PREFIX}/assets/art/candehssa-npcs.webp", "Os habitantes e serviços de Candeh'ssa"),
        ("01-allihanna", "01. Desafio de Allihanna (Nível 1)",        f_des["_id"],  "ato1", 57, 61,  f"{MOD_PREFIX}/assets/art/20-desafios.webp", "Os 20 Desafios Divinos no Labirinto de Valkaria"),
        ("02-ragnar",    "02. Desafio de Ragnar (Nível 2)",           f_des["_id"],  "ato1", 62, 68,  None, None),
        ("03-glorienn",  "03. Desafio de Glórienn (Nível 3)",         f_des["_id"],  "ato1", 69, 74,  None, None),
        ("04-lena",      "04. Desafio de Lena (Nível 4)",             f_des["_id"],  "ato1", 75, 79,  None, None),
        ("05-hyninn",    "05. Desafio de Hyninn (Nível 5)",           f_des["_id"],  "ato2", 80, 86,  None, None),
        ("06-marah",     "06. Desafio de Marah (Nível 6)",            f_des["_id"],  "ato2", 87, 92,  None, None),
        ("07-tenebra",   "07. Desafio de Tenebra (Nível 7)",          f_des["_id"],  "ato2", 93, 97,  None, None),
        ("08-azgher",    "08. Desafio de Azgher (Nível 8)",           f_des["_id"],  "ato2", 98, 103, None, None),
        ("09-tauron",    "09. Desafio de Tauron (Nível 9)",           f_des["_id"],  "ato2", 104, 109, None, None),
        ("10-tanna-toh", "10. Desafio de Tanna-Toh (Nível 10)",       f_des["_id"],  "ato2", 110, 115, None, None),
        ("11-lin-wu",    "11. Desafio de Lin-Wu (Nível 11)",          f_des["_id"],  "ato3", 116, 122, None, None),
        ("12-wynna",     "12. Desafio de Wynna (Nível 12)",           f_des["_id"],  "ato3", 123, 131, None, None),
        ("13-oceano",    "13. Desafio de Oceano (Nível 13)",          f_des["_id"],  "ato3", 132, 137, None, None),
        ("14-thyatis",   "14. Desafio de Thyatis (Nível 14)",         f_des["_id"],  "ato3", 138, 143, None, None),
        ("15-sszzaas",   "15. Desafio de Sszzaas (Nível 15)",         f_des["_id"],  "ato4", 144, 148, None, None),
        ("16-keenn",     "16. Desafio de Keenn (Nível 16)",           f_des["_id"],  "ato4", 149, 155, None, None),
        ("17-megalokk",  "17. Desafio de Megalokk (Nível 17)",        f_des["_id"],  "ato5", 156, 161, None, None),
        ("18-nimb",      "18. Desafio de Nimb (Nível 18)",            f_des["_id"],  "ato5", 162, 167, None, None),
        ("19-khalmyr",   "19. Desafio de Khalmyr (Nível 19)",         f_des["_id"],  "ato5", 168, 174, None, None),
        ("20-valkaria",  "20. Desafio de Valkaria (Nível 20)",        f_des["_id"],  "ato5", 175, 183, f"{MOD_PREFIX}/assets/art/valkaria-estatua.webp", "A Deusa da Ambição — O Desafio Final"),
        ("21-epilogo",   "21. Epílogo — Valkaria Livre e Recompensas",f_guia["_id"], "ato5", 184, 195, f"{MOD_PREFIX}/assets/art/recompensas-torre.webp", "Valkaria Livre, A Torre dos Libertadores e Novas Opções"),
    ]

    journals_out = []
    for idx, (slug, title, fid, ato_key, p1, p2, img_src, img_cap) in enumerate(JOURNAL_SPECS):
        jid = det_id("lv:journal:" + slug)
        pdocs = []
        if img_src:
            pid_img = det_id(f"lv:jpage:{jid}:img")
            pdocs.append({
                "_id": pid_img, "name": "Ilustração Oficial", "type": "image", "src": img_src,
                "title": {"show": True, "level": 1}, "image": {"caption": img_cap or ""},
                "sort": 10000, "flags": {},
            })
        pid_txt = det_id(f"lv:jpage:{jid}:txt")
        content_html = text_to_html(pages_text(p1, p2))
        pdocs.append({
            "_id": pid_txt, "name": title, "type": "text",
            "title": {"show": True, "level": 1},
            "text": {"content": content_html, "format": 1},
            "sort": 20000, "flags": {},
        })

        # Keep full embedded pages for Adventure, write sublevel !journal.pages! for LevelDB pack
        j_full = {
            "_id": jid, "name": title, "folder": fid, "sort": (idx + 1) * 10000,
            "pages": pdocs,
            "flags": {MOD_ID: {"ato": ato_key, "slug": slug}},
            "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
        }
        journals_out.append(j_full)

        j_db = copy.deepcopy(j_full)
        j_db["pages"] = [p["_id"] for p in pdocs]
        kv.append((f"!journal!{jid}", json.dumps(j_db, ensure_ascii=False)))
        for p in pdocs:
            kv.append((f"!journal.pages!{jid}.{p['_id']}", json.dumps(p, ensure_ascii=False)))

    write_leveldb_pack(os.path.join(REPO, "packs", "diarios"), kv)
    return journals_out

# =============================================================================
# PACK 5: AVENTURAS (Adventure — Importador Nativo 1-Clique)
# =============================================================================
def classify_actor_ato(a):
    fn = a.get("flags", {}).get(MOD_ID, {}).get("folderName", "")
    if fn.startswith("00."): return "ato0"
    m = re.match(r'^(\d+)\.', fn)
    if not m: return "ato0"
    n = int(m.group(1))
    if n <= 4: return "ato1"
    if n <= 10: return "ato2"
    if n <= 14: return "ato3"
    if n <= 16: return "ato4"
    return "ato5"

def classify_item_ato(it):
    fn = it.get("flags", {}).get(MOD_ID, {}).get("folderName", "")
    if "Panteão Clássico" in fn or "Criação dos Deuses" in fn or it["name"] in ("Lágrima de Valkaria", "Lembrança do Plano Natal"):
        return "ato0"
    if "Ovo da Fênix" in it["name"] or "Pássaro de Fogo" in it["name"]:
        return "ato3"
    return "ato5"

def build_aventuras_pack(actors, items, scenes, journals):
    ADV_META = [
        ("ato0", "Libertação de Valkaria — Ato 0: Prólogo & Candeh'ssa",
         "Nível 1 · A Busca por Hennd Kalamar, Candeh'ssa (29 NPCs) e Opções de Época",
         f"{MOD_PREFIX}/assets/art/candehssa-npcs.webp", "#b58b35",
         "Comece a Jornada Heroica resgatando <strong>Hennd Kalamar</strong> do covil sszzaazita no Monte Palidor (incluindo o Perigo Complexo <em>Procurar Covil</em>), chegue à cidade planar de <strong>Candeh'ssa</strong> com todos os <strong>29 NPCs de Interesse</strong> com benefícios de afinidade, além da <em>Lágrima de Valkaria</em>, da origem <strong>Criação dos Deuses</strong> (23 poderes <em>Escolhido dos Deuses</em>) e dos 13 poderes concedidos do <strong>Panteão Clássico</strong>."),
        ("ato1", "Libertação de Valkaria — Ato 1: Patamar Iniciante (Desafios 1–4)",
         "Níveis 1 a 4 · Masmorras de Allihanna, Ragnar, Glórienn e Lena",
         f"{MOD_PREFIX}/assets/art/20-desafios.webp", "#2f7a3e",
         "Os quatro primeiros labirintos divinos dentro do semiplano de Valkaria, com <strong>mapas VTT coloridos sem numeração</strong>, todas as ameaças e guardiões (<em>Fallandi</em>, <em>Rornagar</em>, <em>Sharindhallehrannas</em> e <em>Tandan</em>) e diários completos de cada desafio."),
        ("ato2", "Libertação de Valkaria — Ato 2: Patamar Veterano (Desafios 5–10)",
         "Níveis 5 a 10 · Masmorras de Hyninn, Marah, Tenebra, Azgher, Tauron e Tanna-Toh",
         f"{MOD_PREFIX}/assets/art/estatua-valkaria.webp", "#8f3b26",
         "Seis masmorras repletas de ilusões, pacifismo forçado, mortos-vivos, calor abrasador, labirintos de dois andares e enigmas de conhecimento — com <strong>mapas VTT coloridos</strong> (incluindo Hyninn e Tauron completos) e chefes como <em>Prislanya</em>, <em>Ravarimm</em>, <em>Al-khab</em>, <em>Potentius</em>, <em>Sathane</em> e <em>Thwor Khoshkothruk</em>."),
        ("ato3", "Libertação de Valkaria — Ato 3: Patamar Campeão I (Desafios 11–14)",
         "Níveis 11 a 14 · Masmorras de Lin-Wu, Wynna, Oceano e Thyatis",
         f"{MOD_PREFIX}/assets/art/cidade-valkaria.webp", "#26618c",
         "Os desafios épicos de honra, magia descontrolada, profundezas marinhas e fogo imortal — com <strong>mapas oficiais editados sem numeração de mestre</strong> (Lin-Wu e Wynna em mapas duplos integrados), <em>Yon-Ude</em>, <em>Darkazimm</em>, <em>Coriphena</em>, <em>Reyjane, a Fênix Guardiã</em> e a recompensa especial <strong>O Ovo da Fênix / Pássaro de Fogo</strong>."),
        ("ato4", "Libertação de Valkaria — Ato 4: Patamar Campeão II (Desafios 15–16)",
         "Níveis 15 a 16 · Masmorras de Sszzaas e Keenn",
         f"{MOD_PREFIX}/assets/art/valkaria-estatua.webp", "#8a1b1b",
         "Traição venenosa e o Torneio Sangrento do Deus da Guerra — incluindo os mapas oficiais limpos de Sszzaas e Keenn e ameaças brutais como <em>Kuroryuh</em>, <em>Harkash</em> e <em>Turukuto Desu, Guardião de Keenn</em> (ND 18)."),
        ("ato5", "Libertação de Valkaria — Ato 5: Patamar Lenda (Desafios 17–20 + Recompensas)",
         "Níveis 17 a 20 · Megalokk, Nimb, Khalmyr, Avatar de Valkaria e Prêmio dos Libertadores",
         f"{MOD_PREFIX}/assets/art/recompensas-torre.webp", "#a32645",
         "O clímax lendário da campanha! Enfrente monstros primordiais em <strong>Megalokk</strong>, o caos absoluto de <strong>Hit (Nimb)</strong>, o julgamento de <strong>Karlya & Thomar Steelwill (Khalmyr)</strong>, as <strong>20 Réplicas de Guardião</strong> e o próprio <strong>Avatar de Valkaria (ND S)</strong> — com <strong>O Desbravador</strong> (todas as 6 formas), <strong>Andarilho do Horizonte</strong>, <strong>Cavaleiro Libertador</strong> e o epílogo completo."),
    ]

    kv = []
    adventures_out = []
    for idx, (ato_key, title, caption, cover_img, color, summary_html) in enumerate(ADV_META):
        adv_id = det_id("lv:adventure:" + ato_key)
        short_label = title.replace("Libertação de Valkaria — ", "")
        f_actor   = make_folder_doc(f"adv:{ato_key}:actor",   f"Libertação de Valkaria — {short_label}", "Actor",        (idx + 1) * 100000, color)
        f_item    = make_folder_doc(f"adv:{ato_key}:item",    f"Libertação de Valkaria — {short_label}", "Item",         (idx + 1) * 100000, color)
        f_scene   = make_folder_doc(f"adv:{ato_key}:scene",   f"Libertação de Valkaria — {short_label}", "Scene",        (idx + 1) * 100000, color)
        f_journal = make_folder_doc(f"adv:{ato_key}:journal", f"Libertação de Valkaria — {short_label}", "JournalEntry", (idx + 1) * 100000, color)

        adv_actors = []
        for a in actors:
            if classify_actor_ato(a) == ato_key:
                ac = copy.deepcopy(a); ac["folder"] = f_actor["_id"]; adv_actors.append(ac)
        adv_items = []
        for it in items:
            if classify_item_ato(it) == ato_key:
                ic = copy.deepcopy(it); ic["folder"] = f_item["_id"]; adv_items.append(ic)
        adv_scenes = []
        for sc in scenes:
            if sc.get("flags", {}).get(MOD_ID, {}).get("ato") == ato_key:
                scc = copy.deepcopy(sc); scc["folder"] = f_scene["_id"]; adv_scenes.append(scc)
        adv_journals = []
        for j in journals:
            if j.get("flags", {}).get(MOD_ID, {}).get("ato") == ato_key:
                jc = copy.deepcopy(j); jc["folder"] = f_journal["_id"]; adv_journals.append(jc)

        adv_folders = [f for f, arr in [(f_actor, adv_actors), (f_item, adv_items), (f_scene, adv_scenes), (f_journal, adv_journals)] if arr]

        desc_html = (
            f"<p style=\"text-align:justify\">{summary_html}</p><hr />"
            f"<p><strong>Conteúdo incluído nesta importação:</strong></p><ul>"
            f"<li><strong>Ameaças, NPCs e Perigos:</strong> {len(adv_actors)} fichas com tokens oficiais (molduras T20)</li>"
            + (f"<li><strong>Itens, Artefatos, Distinções e Poderes:</strong> {len(adv_items)} documentos prontos</li>" if adv_items else "")
            + f"<li><strong>Mapas / Cenas Táticas:</strong> {len(adv_scenes)} cenas sem numeração de mestre com grade métrica configurada</li>"
            + f"<li><strong>Diários Completos:</strong> {len(adv_journals)} entradas estruturadas do livro oficial</li>"
            + "</ul><p><em>Compatível com Foundry VTT v13 e v14 (Tormenta20 1.5+). Clique em <strong>Importar Aventura</strong> abaixo para trazer tudo organizado ao seu mundo.</em></p>"
        )

        adv_doc = {
            "_id": adv_id, "name": title, "img": cover_img, "caption": caption, "description": desc_html,
            "actors": adv_actors, "combats": [], "items": adv_items, "journal": adv_journals, "scenes": adv_scenes,
            "tables": [], "macros": [], "cards": [], "playlists": [], "folders": adv_folders,
            "folder": None, "sort": (idx + 1) * 100000, "flags": {},
            "_stats": {"coreVersion": "13.341", "systemId": "tormenta20", "systemVersion": "1.5.025"},
        }
        adventures_out.append(adv_doc)
        kv.append((f"!adventures!{adv_id}", json.dumps(adv_doc, ensure_ascii=False)))

    write_leveldb_pack(os.path.join(REPO, "packs", "aventuras"), kv)
    return adventures_out

def verify_all(actors, items, scenes, journals, adventures):
    missing, external = [], []
    def chk(lbl, p):
        if not p: return
        if p.startswith(("http://", "https://")):
            external.append((lbl, p)); return
        if p.startswith(MOD_PREFIX + "/"):
            rel = p[len(MOD_PREFIX) + 1:]
            if not os.path.exists(os.path.join(REPO, rel)):
                missing.append((lbl, p))

    total_emb = 0
    total_eff = 0
    for a in actors:
        chk(f"Actor:{a['name']}", a.get("img"))
        chk(f"Tok:{a['name']}", a.get("prototypeToken", {}).get("texture", {}).get("src"))
        total_emb += len(a.get("items", []))
    for it in items:
        chk(f"Item:{it['name']}", it.get("img"))
        total_eff += len(it.get("effects", []))
    for sc in scenes:
        chk(f"Scene:{sc['name']}", sc.get("background", {}).get("src"))
    for j in journals:
        for p in j.get("pages", []):
            if p.get("type") == "image":
                chk(f"Journal:{j['name']}", p.get("src"))
    for adv in adventures:
        chk(f"Adv:{adv['name']}", adv.get("img"))

    print("\n=== VERIFICAÇÃO FINAL — LIBERTAÇÃO DE VALKARIA (v1.0.0) ===")
    print(f"Aventuras (Importador 1-clique): {len(adventures)}")
    for adv in adventures:
        print(f"  - {adv['name']}: {len(adv['actors'])} atores, {len(adv['items'])} itens, {len(adv['scenes'])} cenas, {len(adv['journal'])} diários")
    print(f"Atores (67 Ameaças + 1 Perigo + 29 NPCs Candeh'ssa): {len(actors)} ({total_emb} itens roláveis embutidos)")
    print(f"Itens (Artefatos, Distinções, Origem, Escolhidos, Panteão Clássico): {len(items)} ({total_eff} Active Effects)")
    print(f"Cenas (Candeh'ssa + 20 Masmorras limpas): {len(scenes)}")
    print(f"Diários Oficiais: {len(journals)}")
    print(f"Total de documentos nos 5 packs: {len(adventures)+len(actors)+len(items)+len(scenes)+len(journals)}")
    print(f"URLs externas: {len(external)} | Arquivos faltando: {len(missing)}")
    if external: print("EXTERNAL:", external[:10])
    if missing:  print("MISSING:", missing[:10])
    assert not external, "External URLs found!"
    assert not missing, "Missing local files found!"

if __name__ == "__main__":
    actors     = build_ameacas_pack()
    items      = build_itens_pack()
    scenes     = build_cenas_pack()
    journals   = build_diarios_pack()
    adventures = build_aventuras_pack(actors, items, scenes, journals)
    verify_all(actors, items, scenes, journals, adventures)
    print("\nALL 5 LEVELDB COMPENDIUMS BUILT & VERIFIED 100%!")
