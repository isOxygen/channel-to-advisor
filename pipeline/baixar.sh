#!/bin/bash
# Baixa legenda (manual en, senão auto en-orig) e data de cada vídeo das linhas DE..ATE de lista-videos.tsv.
# Se o YouTube barrar o seu IP, defina PROXY (ex.: PROXY=socks5h://127.0.0.1:40100).
# Uso: bash baixar.sh DE ATE  (rodar de <corpus>/_build). Grava subs/<id>.*.vtt e datas.tsv (id, upload_date).
A=${1:-1}; B=${2:-300}
sed -n "${A},${B}p" lista-videos.tsv | cut -f1 | while read id; do
  grep -q "^$id	" datas.tsv 2>/dev/null && continue
  d=$(timeout 150 yt-dlp --js-runtimes node ${PROXY:+--proxy "$PROXY"} --skip-download \
      --write-subs --write-auto-subs --sub-langs 'en,en-orig' --sub-format vtt \
      -o "subs/%(id)s.%(ext)s" --print "%(upload_date)s" --no-simulate "https://youtu.be/$id" 2>>baixar.err | tail -1)
  printf '%s\t%s\n' "$id" "${d:-ERRO}" >> datas.tsv
  sleep 2
done
