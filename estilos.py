#!/usr/bin/env python3
"""Árvore de estilos dos Reels da Medicina Legalis.

Este arquivo é a fonte única dos estilos. O ESTILOS.md é gerado a partir dele.

Todo vídeo é: RAIZ (regras fixas) + uma COR (tema) + uma ILUSTRAÇÃO (visual).

Uso:
    python3 estilos.py                    mostra a árvore
    python3 estilos.py md                 grava o ESTILOS.md
    python3 estilos.py confere            confere se está tudo coerente
    python3 estilos.py bonina realista    mostra o estilo pronto de um vídeo (JSON)
"""
import json
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- RAIZ
# Vale para todos os vídeos, de qualquer cor e ilustração.
RAIZ = {
    "formato": "1080x1920, tela cheia de Reels, narrado",
    "metodo": "pesquisa com fontes, roteiro para aprovação, só depois a produção",
    "estrutura": [
        "Abertura: marca em animação rápida (menos de 1 s), jogada para cima; "
        "título em fade in rápido, com tempo para ler. Não ler o nome da marca.",
        "Tema: o que vai ser falado.",
        "Por que importa.",
        "Dois pontos de aprendizagem, numerados.",
        "Fechamento: mensagem prática e a logo, sem corte seco.",
    ],
    "marca": {
        "assinatura": "conhecimento médico pericial",
        "arroba": "@medicinalegalis",
        "dourado": "sempre presente, em qualquer cor de fundo",
    },
    "som": {
        "voz": "Lucas (ElevenLabs)",
        "abertura": "um único sopro de ar, suave, bem abaixo da voz",
        "volume": "-14 LUFS",
    },
    "capa": [
        "Segue o estilo do vídeo.",
        "Título, imagem e logo dentro do quadrado central (cabe na grade do perfil).",
        "Abaixo da logo, duas linhas finas e discretas: nome completo, CRM e RQE; "
        "e a especialidade. Não escrever a palavra \"médico\".",
    ],
    "texto_do_post": [
        "Curto (cerca de 800 a 970 caracteres), com emojis.",
        "Começa por \"OBJETIVOS DE APRENDIZAGEM\".",
        "Entregue no chat, em caixa de copiar, e também em arquivo.",
        "Termina com as fontes e as hashtags.",
    ],
}

# ---------------------------------------------------------------- CORES
# A cor diz o TEMA do vídeo. "tema" vazio = ainda não definido pelo Dr. Leandro.
CORES = {
    "pastel": {
        "nome": "Pastel",
        "tema": "História da medicina",
        "sugestao": "",
        "fundo": "#E6D7BC",
        "fundo_css": "#E6D7BC",
        "nota": "papel envelhecido; texto escuro",
        "texto": "#33291F",
        "dourado": "#A67C3D",
        "dourado_claro": "#80571F",
    },
    "verde": {
        "nome": "Verde médico",
        "tema": "Medicina mesmo: clínica, exames e tratamentos",
        "sugestao": "",
        "fundo": "#125C4E",
        "fundo_css": "radial-gradient(circle at 50% 38%,#1F7E6B 0%,#125C4E 58%,#08332B 100%)",
        "nota": "",
        "texto": "#F7F1E3",
        "dourado": "#C8A25A",
        "dourado_claro": "#E9CC8E",
    },
    "azul": {
        "nome": "Azul-marinho",
        "tema": "",
        "sugestao": "Justiça, perícia e leis",
        "fundo": "#1F2A4D",
        "fundo_css": "radial-gradient(circle at 50% 38%,#2C3A6C 0%,#1F2A4D 55%,#151C37 100%)",
        "nota": "",
        "texto": "#F5F0E6",
        "dourado": "#B89968",
        "dourado_claro": "#E3CB98",
    },
    "bonina": {
        "nome": "Bonina",
        "tema": "",
        "sugestao": "Saúde e sociedade: planos de saúde, políticas e a relação com o paciente",
        "fundo": "#85184F",
        "fundo_css": "radial-gradient(circle at 50% 38%,#A82869 0%,#85184F 55%,#5C0E36 100%)",
        "nota": "",
        "texto": "#FBF4E8",
        "dourado": "#C9A45C",
        "dourado_claro": "#EBCB8B",
    },
    "pardo": {
        "nome": "Papel pardo",
        "tema": "",
        "sugestao": "Histórias de crime, investigação e tribunal",
        "fundo": "#C49C72",
        "fundo_css": "#C49C72",
        "nota": "textura de papel pardo; texto escuro e destaque em vermelho-tijolo (#861C10)",
        "texto": "#26180C",
        "dourado": "#70470F",
        "dourado_claro": "#70470F",
    },
}

# ---------------------------------------------------------------- ILUSTRAÇÕES
# A ilustração diz o VISUAL do vídeo.
ILUSTRACOES = {
    "grafico": {
        "nome": "Gráfico",
        "quando": "Dados e conceitos, quando não há imagem que ajude",
        "regras": ["Números, ícones e textos animados."],
        "capa": "Fundo limpo em degradê, título com uma palavra em itálico dourado "
                "e um único objeto em 3D ligado ao tema.",
    },
    "tracos-finos": {
        "nome": "Traços finos",
        "quando": "Histórias antigas, sem imagens da época",
        "regras": [
            "Desenhos de linha que se desenham na tela.",
            "Papel envelhecido e documentos de época.",
        ],
        "capa": "Fundo limpo, título e um único objeto ligado ao tema.",
    },
    "historico": {
        "nome": "Histórico",
        "quando": "Histórias com fotografias reais e datas para seguir",
        "regras": [
            "Fotografias de época inteiras, numa linha do tempo com o ano em destaque.",
            "Visual realista e limpo: fundo liso em degradê, sem textura de papel.",
            "Nada caricaturado e nada com cara de recorte de papel.",
            "Mesma tonalidade em todas as fotos, zoom lento e legenda curta ao lado de um fio dourado.",
            "Dizer quem está na foto; se não houver foto da pessoa, dizer isso na tela.",
            "Dar o crédito da imagem.",
        ],
        "capa": "A imagem histórica principal, com o título.",
    },
    "gravura": {
        "nome": "Gravura de época",
        "quando": "Histórias sem fotos livres, ou em que não convém mostrar as pessoas reais",
        "regras": [
            "Desenhos a bico de pena em sépia, com poucos toques de cor, direto sobre o papel.",
            "As bordas do desenho se fundem no papel: sem moldura e sem recorte.",
            "O desenho aparece como tinta se espalhando, com zoom lento.",
            "Conferir se a idade e a época das pessoas batem com a história.",
            "Não mostrar a cena do crime nem as vítimas.",
            "Avisar na tela que a ilustração foi gerada por IA.",
        ],
        "capa": "O desenho mais forte da história, com o título por cima.",
    },
    "imagens-de-epoca": {
        "nome": "Imagens de época",
        "quando": "Histórias com fotos, gravuras ou documentos reais",
        "regras": [
            "Fotos e gravuras reais, de domínio público ou do acervo da família.",
            "Pode combinar com traços finos.",
            "Dar o crédito da imagem.",
        ],
        "capa": "A imagem histórica principal, com o título.",
    },
    "colagem": {
        "nome": "Colagem de jornal",
        "quando": "Estudos e notícias, em tom lúdico",
        "regras": [
            "Gravuras antigas recortadas e papel rasgado.",
            "Letras de jornal recortadas e rabiscos à mão.",
            "Movimento em pequenos saltos, como colagem feita à mão.",
        ],
        "capa": "Colagem com letras recortadas e um personagem.",
    },
    "realista": {
        "nome": "Realista",
        "quando": "Temas que tocam pessoas: pacientes, famílias, decisões de saúde",
        "regras": [
            "Fotos e ilustrações realistas, em tela cheia ou em cartões.",
            "Zoom lento e transições suaves.",
            "Avisar na tela quando a imagem for ilustrativa ou gerada por IA.",
            "Nunca usar rosto de pessoa real sem autorização.",
            "Documentos e telas simulados levam o aviso \"representação ilustrativa\".",
        ],
        "capa": "Uma foto realista forte, com o título por cima.",
    },
}

# ---------------------------------------------------------------- VÍDEOS FEITOS
# "cor" = a cor da capa atual. "ilustracao" vazia = não registrada.
VIDEOS = [
    (1, "curativo-bem-feito", "verde", ""),
    (2, "phineas-gage", "pastel", ""),
    (3, "sedacao-anestesista", "verde", ""),
    (4, "semmelweis-v2", "azul", "tracos-finos"),
    (5, "bolsa-do-residente", "azul", ""),
    (6, "enamed-quem-pode-ser-medico", "azul", ""),
    (7, "ia-muda-de-ideia-final", "azul", ""),
    (8, "exame-melhorou-narrado", "azul", ""),
    (9, "quem-paga-a-pericia", "azul", ""),
    (10, "onze-segundos", "bonina", ""),
    (11, "hansen-condenado", "azul", ""),
    (12, "stf-o-que-analisou", "pastel", ""),
    (13, "mascara-ombredanne", "pastel", "imagens-de-epoca"),
    (14, "anestesista-de-itabira", "pastel", "imagens-de-epoca"),
    (15, "onze-canceres", "verde", "colagem"),
    (16, "bronquiolite-quem-paga", "bonina", "realista"),
    (17, "whatsapp-responder", "azul", "realista"),
    (18, "quanto-vale-um-olho", "pastel", "imagens-de-epoca"),
    (19, "menina-de-lassance", "pastel", "historico"),
    (20, "fotos-que-faltaram", "azul", "realista"),
    (21, "vespera-da-singularidade", "verde", "realista"),
    (22, "exame-complementar", "verde", "realista"),
    (23, "operar-ou-nao", "verde", "realista"),
    (24, "dose-do-exercicio", "bonina", "realista"),
    (25, "sete-horas-sem-pulso", "azul", "realista"),
    (26, "colonoscopia-normal", "verde", "realista"),
    (27, "primeira-voz-do-ano", "bonina", "realista"),
    (28, "o-que-tem-na-caneta", "verde", "realista"),
    (29, "licenca-paternidade", "azul", "realista"),
    (30, "auxilio-negado", "bonina", "realista"),
    (31, "rolo-de-papel", "pastel", "historico"),
    (32, "duas-pericias", "azul", "realista"),
    (33, "lapide-dos-oculos", "pastel", "historico"),
    (34, "receita-para-todos", "verde", "realista"),
    (35, "ele-confessou", "pardo", "gravura"),
]


# ---------------------------------------------------------------- FUNÇÕES
def estilo(cor: str, ilustracao: str) -> dict:
    """Junta raiz + cor + ilustração: o estilo pronto de um vídeo."""
    if cor not in CORES:
        raise KeyError(f"cor desconhecida: {cor}. Opções: {', '.join(CORES)}")
    if ilustracao not in ILUSTRACOES:
        raise KeyError(f"ilustração desconhecida: {ilustracao}. Opções: {', '.join(ILUSTRACOES)}")
    return {"raiz": RAIZ, "cor": {"chave": cor, **CORES[cor]},
            "ilustracao": {"chave": ilustracao, **ILUSTRACOES[ilustracao]}}


def tema_de(cor: str) -> str:
    c = CORES[cor]
    return c["tema"] or f"a definir (sugestão: {c['sugestao']})"


def arvore() -> str:
    """A árvore em texto."""
    L = ["Medicina Legalis", "├── RAIZ: regras fixas de todo vídeo"]
    for i, p in enumerate(RAIZ["estrutura"], 1):
        L.append(f"│   ├── {i}. {p.split(':')[0].rstrip('.')}")
    L.append("│   └── voz, som de abertura, capa e texto do post")
    L.append("├── COR: o tema")
    ks = list(CORES)
    for k in ks:
        L.append(f"│   {'└' if k == ks[-1] else '├'}── {k}: {tema_de(k)}")
    L.append("├── ILUSTRAÇÃO: o visual")
    ks = list(ILUSTRACOES)
    for k in ks:
        L.append(f"│   {'└' if k == ks[-1] else '├'}── {k}: {ILUSTRACOES[k]['quando'].lower()}")
    L.append("└── VÍDEOS: cada um é raiz + cor + ilustração")
    for n, pasta, cor, il in VIDEOS:
        L.append(f"    {'└' if n == VIDEOS[-1][0] else '├'}── {n:>2}. {pasta}: {cor}" + (f" + {il}" if il else ""))
    return "\n".join(L)


def md() -> str:
    """O texto do ESTILOS.md."""
    o = ["# Árvore de estilos dos Reels", "",
         "> Arquivo gerado por `estilos.py`. Para mudar, edite o `estilos.py` e rode `python3 estilos.py md`.", "",
         "Todo vídeo é a soma de três escolhas:", "",
         "1. **Raiz**: as regras fixas, iguais em todos os vídeos.",
         "2. **Cor**: diz o tema.",
         "3. **Ilustração**: diz o visual.", "",
         "```", arvore(), "```", "",
         "## Raiz: o que nunca muda", "",
         f"- **Formato:** {RAIZ['formato']}.", f"- **Método:** {RAIZ['metodo']}.",
         f"- **Assinatura da marca:** {RAIZ['marca']['assinatura']}.",
         f"- **Dourado:** {RAIZ['marca']['dourado']}.",
         f"- **Voz:** {RAIZ['som']['voz']}.", f"- **Som da abertura:** {RAIZ['som']['abertura']}.", "",
         "### Estrutura do vídeo", ""]
    o += [f"{i}. {p}" for i, p in enumerate(RAIZ["estrutura"], 1)]
    o += ["", "### Capa", ""] + [f"- {p}" for p in RAIZ["capa"]]
    o += ["", "### Texto do post", ""] + [f"- {p}" for p in RAIZ["texto_do_post"]]
    o += ["", "## Cor: o tema", "", "| Cor | Tema | Fundo | Texto | Dourado |", "|---|---|---|---|---|"]
    for k, c in CORES.items():
        o.append(f"| **{c['nome']}** (`{k}`) | {tema_de(k)} | `{c['fundo']}` | `{c['texto']}` | `{c['dourado_claro']}` |")
    o += ["", "## Ilustração: o visual", ""]
    for k, v in ILUSTRACOES.items():
        o += [f"### {v['nome']} (`{k}`)", "", f"**Quando usar:** {v['quando']}.", ""]
        o += [f"- {r}" for r in v["regras"]] + [f"- **Capa:** {v['capa']}", ""]
    o += ["## Vídeos feitos", "", "| Nº | Pasta | Cor | Ilustração |", "|---|---|---|---|"]
    for n, pasta, cor, il in VIDEOS:
        o.append(f"| {n} | {pasta} | {cor} | {il or 'não registrada'} |")
    o += ["", "## Como escolher o estilo de um vídeo novo", "",
          "1. Qual é o tema? Ele define a **cor**.",
          "2. Que imagens existem ou combinam? Isso define a **ilustração**.",
          "3. A **raiz** vale sempre.", "",
          "Exemplo: `python3 estilos.py bonina realista` mostra o estilo completo desse vídeo.", ""]
    return "\n".join(o)


def confere() -> list:
    """Lista os problemas encontrados. Lista vazia = tudo certo."""
    P = []
    hexa = re.compile(r"^#[0-9A-Fa-f]{6}$")
    campos = {"nome", "tema", "sugestao", "fundo", "fundo_css", "nota", "texto", "dourado", "dourado_claro"}
    for k, c in CORES.items():
        if set(c) != campos:
            P.append(f"cor {k}: campos diferentes do padrão")
        for f in ("fundo", "texto", "dourado", "dourado_claro"):
            if not hexa.match(c.get(f, "")):
                P.append(f"cor {k}: {f} não é uma cor válida")
        if not (c["tema"] or c["sugestao"]):
            P.append(f"cor {k}: sem tema e sem sugestão")
    for k, v in ILUSTRACOES.items():
        if not v.get("regras") or not v.get("quando") or not v.get("capa"):
            P.append(f"ilustração {k}: falta regra, uso ou capa")
    nums = [v[0] for v in VIDEOS]
    if nums != list(range(1, len(VIDEOS) + 1)):
        P.append("vídeos: a numeração tem falha ou repetição")
    for n, pasta, cor, il in VIDEOS:
        if cor not in CORES:
            P.append(f"vídeo {n}: cor desconhecida ({cor})")
        if il and il not in ILUSTRACOES:
            P.append(f"vídeo {n}: ilustração desconhecida ({il})")
    if len(RAIZ["estrutura"]) != 5:
        P.append("raiz: a estrutura deve ter 5 partes")
    return P


def main(a: list) -> int:
    if not a:
        print(arvore())
    elif a == ["md"]:
        Path(__file__).with_name("ESTILOS.md").write_text(md(), encoding="utf-8")
        print("ESTILOS.md gravado")
    elif a == ["confere"]:
        P = confere()
        print("\n".join(P) if P else "tudo certo")
        return 1 if P else 0
    elif len(a) == 2:
        try:
            print(json.dumps(estilo(*a), ensure_ascii=False, indent=2))
        except KeyError as e:
            print(e.args[0])
            return 1
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
