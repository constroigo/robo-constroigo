"""Configurações do robô Constrói GO.

Para mudar temas, horários ou anunciantes, edite só este arquivo.
"""

AUTOR = "Higor Siqueira"
FOTO_AUTOR = "assets/higor.jpg"  # foto redonda no rodapé; deixe "" para não usar
PERFIL = "@constroigo"

# Cada horário tem um tema e as buscas usadas no Google Notícias.
HORARIOS = {
    "manha": {
        "rotulo": "Notícia do dia",
        "buscas": [
            "construção civil Goiás",
            "mercado imobiliário Goiânia",
            "construção civil Brasil",
            "Sinduscon-GO",
        ],
    },
    "meiodia": {
        "rotulo": "Infraestrutura e energia",
        "buscas": [
            "infraestrutura Goiás obra",
            "rodovia Goiás Goinfra",
            "energia Goiás",
            "saneamento Goiás obra",
        ],
    },
    "tarde": {
        "rotulo": "Obras, máquinas e tecnologia",
        "buscas": [
            "obra Goiânia",
            "máquinas pesadas construção",
            "tecnologia construção civil",
            "lançamento imobiliário Goiânia",
        ],
    },
}

# Fontes indicadas pelo Higor. O robô busca notícias delas todo dia e dá preferência a elas.
# "busca": como procurar no Google Notícias (nome do órgão/veículo ou site:dominio).
FONTES_PREFERIDAS = [
    {"nome": "DNIT", "busca": "DNIT Goiás OR DNIT rodovia", "tipo": "Órgão federal"},
    {"nome": "ANTT", "busca": "ANTT concessão rodovia OR ANTT ferrovia", "tipo": "Órgão federal"},
    {"nome": "Goinfra", "busca": "Goinfra", "tipo": "Órgão estadual"},
    {"nome": "Seinfra Goiânia", "busca": "Seinfra Goiânia OR \"Prefeitura de Goiânia\" obras pavimentação", "tipo": "Órgão municipal"},
    {"nome": "Seinfra Aparecida", "busca": "\"Aparecida de Goiânia\" obras OR asfalto", "tipo": "Órgão municipal"},
    {"nome": "CBIC", "busca": "CBIC construção", "tipo": "Entidade"},
    {"nome": "Sinduscon-GO", "busca": "Sinduscon-GO OR \"Sinduscon Goiás\" OR \"CUB Goiás\"", "tipo": "Entidade"},
    {"nome": "CREA-GO", "busca": "CREA-GO OR \"Crea Goiás\"", "tipo": "Conselho"},
    {"nome": "Confea", "busca": "Confea engenharia", "tipo": "Conselho"},
    {"nome": "CAU/GO", "busca": "\"CAU/GO\" OR \"CAU Goiás\" arquitetura", "tipo": "Conselho"},
    {"nome": "Sobratema", "busca": "Sobratema OR site:sobratema.org.br", "tipo": "Máquinas"},
    {"nome": "Revista M&T", "busca": "\"Revista M&T\" OR site:revistamt.com.br", "tipo": "Máquinas"},
    {"nome": "Construmarket", "busca": "Construmarket", "tipo": "Construção"},
    {"nome": "Grandes Construções", "busca": "\"Grandes Construções\" OR site:grandesconstrucoes.com.br", "tipo": "Construção"},
    {"nome": "Jornal da Construção Civil", "busca": "\"Jornal da Construção Civil\"", "tipo": "Construção"},
    {"nome": "Construction Briefing", "busca": "\"Construction Briefing\" Brasil", "tipo": "Máquinas"},
]

# Faixa "Oferecimento": um anunciante por post, em rodízio.
# Para usar a logo, coloque o arquivo em assets/patrocinadores/ e preencha "logo".
PATROCINADORES = [
    {"nome": "H2R Engenharia", "logo": "assets/patrocinadores/h2r.png",
     "contato": ["@h2rengenhariagoiania · (62) 3249-5980", "contato@h2rengenharia.com.br"]},
    {"nome": "Siqueira Locação", "logo": "assets/patrocinadores/siqueira-locacao.png"},
    {"nome": "Histórias Helvécia", "logo": "assets/patrocinadores/historias-helvecia.png"},
    {"nome": "H2R Incorp", "logo": "assets/patrocinadores/h2r-incorp.png"},
    {"nome": "H2R Energia", "logo": "assets/patrocinadores/h2r-energia.png"},
    # Parceiros externos: só entram quando escolhidos (post especial ou categoria), fora do rodízio.
    {"nome": "Setmaier Engenharia", "logo": "assets/patrocinadores/setmaier.png", "rodizio": False,
     "contato": ["@setmaierengenharia", "Casas de alto padrão em Goiás"]},
    {"nome": "Recurso Sustentável", "logo": "assets/patrocinadores/recurso-sustentavel.png", "rodizio": False},
    {"nome": "Celha Pelá", "logo": "assets/patrocinadores/celha-pela.png", "rodizio": False,
     "contato": ["@celhapela · (62) 98124-5267", "pelarquitetura@gmail.com"]},
    {"nome": "Sinduscon-GO", "logo": "assets/patrocinadores/sinduscon-go.png", "rodizio": False,
     "contato": ["@sinduscongo · (62) 3095-5162", "sinduscongoias.com.br"]},
    {"nome": "XCO Engenharia", "logo": "assets/patrocinadores/xco-engenharia.png", "rodizio": False,
     "contato": ["@pollyanacarvalho.eng", "Vistorias, laudos e perícias"]},
    {"nome": "Santa Tereza", "logo": "assets/patrocinadores/santa-tereza.png", "rodizio": False,
     "contato": ["(62) 3282-3347", "contato@stereza.com.br"]},
    {"nome": "Engenharia Curiosa", "logo": "assets/patrocinadores/engenharia-curiosa.png", "rodizio": False,
     "contato": ["YouTube @engenhariacuriosa9408", "Por Cezar Mortari"]},
]

# Anunciante preferido por assunto do post (o resto entra em rodízio).
PATROCINADOR_POR_CATEGORIA = {
    "INFRAESTRUTURA": "Siqueira Locação",
    "MÁQUINAS E EQUIPAMENTOS": "Siqueira Locação",
    "SANEAMENTO": "Siqueira Locação",
    "MERCADO IMOBILIÁRIO": "Histórias Helvécia",
    "OBRAS": "H2R Engenharia",
    "MERCADO DE TRABALHO": "H2R Engenharia",
    "ENERGIA": "H2R Energia",
    "TECNOLOGIA": "H2R Energia",
    "ECONOMIA": "H2R Incorp",
    "NOVIDADE": "H2R Engenharia",
    "MEIO AMBIENTE": "Recurso Sustentável",
    "ALTO PADRÃO": "Setmaier Engenharia",
    "REGULARIZAÇÃO": "Celha Pelá",
    "LEGISLAÇÃO": "Celha Pelá",
}

HASHTAGS_FIXAS = ["#construcaocivil", "#goias", "#goiania", "#engenharia"]

# Só considera notícias publicadas nas últimas X horas.
JANELA_HORAS = 48

# Notícias sobre estes assuntos levam o oferecimento da Setmaier (casas de alto padrão, luxo, condomínios).
TERMOS_ALTO_PADRAO = ["alto padrão", "luxo", "condomínio fechado", "condomínios fechados", "casa de luxo",
                      "mansão", "mansões", "residencial de luxo", "alto luxo"]

# Regularização e documentação de imóveis levam o oferecimento da arquiteta Celha Pelá.
TERMOS_REGULARIZACAO = ["averbação", "averbar", "habite-se", "regularização", "regularizar", "escritura",
                        "matrícula do imóvel", "cartório", "usucapião", "reurb", "certidão de conclusão",
                        "documentação do imóvel", "georreferenciamento"]

# Linha editorial de cores (tema do card por tipo de notícia).
#   vermelho = alerta | azul = notícias do dia a dia | claro (branco) = mercado imobiliário e incorporação
#   amarelo = máquinas, equipamentos e infraestrutura | preto = alto padrão e luxo
#   verde = meio ambiente e sustentabilidade
# Nos especiais: "selo" (ex.: "Constrói GO esteve lá") e "especialista": true (moldura dourada
# para textos assinados por convidados).
TEMA_POR_CATEGORIA = {
    "MEIO AMBIENTE": "verde",
    "SUSTENTABILIDADE": "verde",
    "MERCADO IMOBILIÁRIO": "claro",
    "INFRAESTRUTURA": "amarelo",
    "MÁQUINAS E EQUIPAMENTOS": "amarelo",
    "SANEAMENTO": "amarelo",
    "ENERGIA": "amarelo",
    "ALTO PADRÃO": "preto",
}
TERMOS_ALERTA = ["alerta", "atenção", "prazo final", "último prazo", "multa", "despenca", "desaba",
                 "interdição", "interditad", "colapso", "risco de"]

MAX_HASHTAGS = 5  # limite do Instagram; #constroigo não entra (é o próprio perfil)


def limpar_hashtags(texto):
    """Deixa no máximo 5 hashtags (sem #constroigo), todas na última linha."""
    import re
    tags, vistas = [], set()
    for t in re.findall(r"#\w+", texto):
        k = t.lower()
        if k == "#constroigo" or k in vistas:
            continue
        vistas.add(k)
        tags.append(t)
    corpo = re.sub(r"[ \t]*#\w+", "", texto)
    corpo = re.sub(r"\n{3,}", "\n\n", corpo).rstrip()
    return corpo + ("\n\n" + " ".join(tags[:MAX_HASHTAGS]) if tags else "")
