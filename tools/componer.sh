#!/usr/bin/env bash
# Compone AliadaOS para PC con los programas de DashOS ya compilados. No compila nada de DashOS.
#
#   DASHOS=ruta tools/componer.sh [SALIDA]
#
# DASHOS es una copia de DashOS en el commit de `dashos.commit`, con `make -C kernel x86-uso-imagen SIN_LINUX=1` ya hecho.
# Deja en SALIDA (de serie, build/) el sistema, `aliadaos-pc.sys`, y su disco, `aliadaos-pc.img`.
set -euo pipefail
aqui=$(cd "$(dirname "$0")/.." && pwd)
: "${DASHOS:?falta DASHOS=ruta de la copia de DashOS}"
dashos=$(cd "$DASHOS" && pwd)
salida=${1:-$aqui/build}
mkdir -p "$salida"
salida=$(cd "$salida" && pwd)

quiere=$(cat "$aqui/dashos.commit")
tiene=$(git -C "$dashos" rev-parse HEAD)
if [ "$quiere" != "$tiene" ]; then
    echo "componer: DashOS está en $tiene y esta receta pide $quiere (dashos.commit)" >&2
    exit 1
fi

receta=$aqui/recipes/aliadaos-pc.toml
# Las mismas carpetas que usa DashOS para su receta de PC (`componer_x86`, en kernel/Makefile).
de=("$dashos/caja/build-x86-uso" "$dashos/usuario/target/x86_64-unknown-none/release" "$dashos/ordenes/target/x86_64-unknown-none/release")
opciones=()
for c in "${de[@]}"; do opciones+=(--from "$c"); done
export PYTHONDONTWRITEBYTECODE=1
python3 "$dashos/tools/componer.py" "$receta" "$salida/aliadaos-pc.sys" --recipes "$dashos/recipes" "${opciones[@]}"
(cd "$dashos/recipes/check" && cargo run --quiet --release -- "$salida/aliadaos-pc.sys") > "$salida/aliadaos-pc.txt"

DASHOS_ARQ=x86_64 DASHOS_DISCO=uso DASHOS_RECETA=$receta DASHOS_RECETAS=$dashos/recipes \
    python3 "$dashos/tools/disco_archivos.py" "$salida/aliadaos-pc.img" "$dashos/archivos/dashfs/target/release/dashfs-ar"
echo "componer: $salida/aliadaos-pc.sys y $salida/aliadaos-pc.img"
