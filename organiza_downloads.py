#!/usr/bin/env python3
"""Organiza uma pasta (ex.: Downloads) em subpastas por tipo de arquivo.

Uso:
    python3 organiza_downloads.py [caminho_da_pasta] [--mover]

Sem --mover, apenas mostra o que seria feito (dry-run), sem mover nada.
Com --mover, move os arquivos para as subpastas.
"""
import shutil
import sys
from pathlib import Path

CATEGORIAS = {
    "Imagens": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documentos": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt"},
    "Planilhas": {".xls", ".xlsx", ".csv", ".ods"},
    "Apresentacoes": {".ppt", ".pptx", ".odp"},
    "Musicas": {".mp3", ".wav", ".flac", ".ogg"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi"},
    "Compactados": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Instaladores": {".exe", ".msi", ".dmg", ".apk", ".deb"},
}


def categoria(arquivo: Path) -> str:
    ext = arquivo.suffix.lower()
    for nome, exts in CATEGORIAS.items():
        if ext in exts:
            return nome
    return "Outros"


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pasta = Path(args[0]).expanduser() if args else Path.home() / "Downloads"
    mover = "--mover" in sys.argv

    if not pasta.is_dir():
        print(f"Pasta não encontrada: {pasta}")
        return 1

    arquivos = [p for p in pasta.iterdir() if p.is_file()]
    if not arquivos:
        print(f"Nada para organizar em {pasta}")
        return 0

    for arq in sorted(arquivos):
        destino = pasta / categoria(arq) / arq.name
        acao = "MOVER" if mover else "simularia mover"
        print(f"[{acao}] {arq.name} -> {destino.parent.name}/")
        if mover:
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(arq), str(destino))

    modo = "movidos" if mover else "seriam movidos (rode com --mover para aplicar)"
    print(f"\n{len(arquivos)} arquivo(s) {modo}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
