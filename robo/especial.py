"""Post especial (fora das notícias): novidades da página, sugestões do Higor etc.

Uso: python -m robo.especial especiais/arquivo.json
O JSON tem: tag, chamada, titulo, mostrar_marca, texto, itens, fonte, legenda e,
opcionalmente, patrocinador (nome), tema (marinho|claro|amarelo|azul) e layout
(classico|caixa|barra).
"""

from .config import limpar_hashtags
import json
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from .arte import _logo, proximo_estilo, renderizar
from .config import PATROCINADORES
from .preparar import escolher_patrocinador, saida

FUSO = ZoneInfo("America/Sao_Paulo")


def main() -> None:
    dados = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    agora = datetime.now(FUSO)
    pasta = Path("posts") / f"{agora:%Y-%m-%d}-especial-{agora:%H%M%S}"

    nome = dados.get("patrocinador")
    patrocinador = next((p for p in PATROCINADORES if p["nome"] == nome), None) if nome else None
    patrocinador = patrocinador or escolher_patrocinador(agora, "especial", dados.get("tag", ""))
    if dados.get("sem_patrocinador"):
        patrocinador = None
    estilo = proximo_estilo(dados.get("layout"), dados.get("tema"))

    cards = dados.get("cards") or [dados]
    for i, card in enumerate(cards, start=1):
        base = {**dados, **card}
        contexto = {k: base.get(k) for k in ("tag", "chamada", "titulo", "mostrar_marca", "texto", "itens", "local",
                                              "autor", "foto_autor", "selo", "especialista", "anonimo")}
        contexto["fonte"] = base.get("fonte") or base.get("sub")
        contexto["patrocinador"] = _logo(patrocinador) if patrocinador else None
        destino = pasta / ("post.jpg" if len(cards) == 1 else f"post-{i}.jpg")
        if base.get("imagem_url") and not card.get("imagem"):
            import requests
            pasta.mkdir(parents=True, exist_ok=True)
            arq = pasta / f"foto-{i}.jpg"
            r = requests.get(base["imagem_url"], timeout=60, headers={"User-Agent": "Mozilla/5.0"})
            r.raise_for_status()
            arq.write_bytes(r.content)
            base["imagem"] = str(arq)
        if base.get("busca_foto") and not base.get("imagem"):
            from .imagens import pixabay
            pasta.mkdir(parents=True, exist_ok=True)
            foto = pixabay(base["busca_foto"], pasta / f"foto-{i}.jpg", base.get("titulo", ""), base.get("categoria_foto", ""))
            if foto:
                base["imagem"], base["credito_imagem"] = str(foto["arquivo"]), foto["credito"]
                print(f"card {i}: {foto['credito']}")
        if base.get("imagem"):
            contexto.update({
                "destaque": base.get("destaque", ""), "manchete": base.get("titulo", ""),
                "resumo": base.get("texto", ""), "tam_destaque": 200, "tam_manchete": base.get("tam_titulo", 76),
                "imagem": {"uri": Path(base["imagem"]).resolve().as_uri(), "credito": base.get("credito_imagem", ""),
                           "clara": bool(base.get("imagem_clara")), "posicao": base.get("posicao_imagem", "")},
            })
            renderizar("noticia_foto.html", contexto, estilo, destino)
        else:
            renderizar("especial.html", contexto, estilo, destino)
    if len(cards) > 1:
        import shutil
        shutil.copy(pasta / "post-1.jpg", pasta / "post.jpg")  # capa, para a prévia
        if dados.get("reel") is True:  # carrossel publicado como Reel com a vinheta
            from . import video
            video.gerar_slides(sorted(pasta.glob("post-*.jpg"), key=lambda p: int(p.stem.split("-")[1])),
                               pasta / "video.mp4")
    else:
        from . import video
        reel = dados.get("reel")  # true força Reel, false desliga, ausente alterna
        if reel is not False and (reel is True or video.ativo()) and not (pasta / "video.mp4").exists():
            video.gerar(pasta / "post.jpg", pasta / "video.mp4")
    from . import story
    story.gerar(pasta / "post.jpg", pasta / "story.jpg", video=(pasta / "video.mp4").exists())

    post = {
        "categoria": dados.get("tag", "ESPECIAL"),
        "manchete": dados.get("titulo") or dados.get("chamada") or "Post especial",
        "legenda_final": limpar_hashtags(dados["legenda"]),
        "horario": "especial",
        "alertas": [],
        "colaboradores": dados.get("colaboradores", []),
        "patrocinador": patrocinador["nome"] if patrocinador else "",
        "estilo": f"{estilo['nome_tema']}/{estilo['layout']}",
        "noticia": {"titulo": "Post especial (sem notícia de origem)", "link": "", "fonte": "Constrói GO"},
        "criado_em": agora.isoformat(),
    }
    (pasta / "post.json").write_text(json.dumps(post, ensure_ascii=False, indent=2), encoding="utf-8")
    saida("pasta", pasta.as_posix())


if __name__ == "__main__":
    main()
