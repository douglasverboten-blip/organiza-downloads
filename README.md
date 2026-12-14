# organiza-downloads

Script em Python que organiza uma pasta (ex.: Downloads) em subpastas por
tipo de arquivo: Imagens, Documentos, Planilhas, Apresentações, Músicas,
Vídeos, Compactados, Instaladores e Outros.

## Como usar

Primeiro só simula — não move nada:

    python3 organiza_downloads.py ~/Downloads

Se a simulação estiver certa, organiza de verdade:

    python3 organiza_downloads.py ~/Downloads --mover

## O que aprendi fazendo
- `pathlib` para lidar com caminhos e extensões
- Dicionários para mapear categorias de arquivos
- Modo dry-run como proteção antes de qualquer ação destrutiva
