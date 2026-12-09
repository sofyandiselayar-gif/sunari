#!/usr/bin/env bash
# Bundel siap kirim: 9 gambar katalog WA Paket Dinner + DESKRIPSI_WHATSAPP.txt
# Hasil: export/SunaRi_Paket_Dinner_Katalog_WhatsApp.zip (folder export/ tidak di-commit)
set -euo pipefail
cd "$(dirname "$0")/.."

SRC=social/paket-dinner-wa
NAME=SunaRi_Paket_Dinner_Katalog_WhatsApp
TMP=$(mktemp -d)
DIR="$TMP/$NAME"
mkdir -p "$DIR/pratinjau" export

names=(sampul prasmanan ikan-bakar udang-krispi sate-ayam cah-kangkung tahu-tempe isi-paket cara-pesan)
for i in "${!names[@]}"; do
  n=$(printf "%02d" $((i + 1)))
  cp "$SRC/wa-dinner-$n.png" "$DIR/${n}_${names[$i]}.png"
done
cp "$SRC/DESKRIPSI_WHATSAPP.txt" "$DIR/"
cp "$SRC/pratinjau-katalog.jpg" "$DIR/pratinjau/pratinjau-urutan.jpg"

rm -f "export/$NAME.zip"
(cd "$TMP" && zip -qrX "$OLDPWD/export/$NAME.zip" "$NAME")
rm -rf "$TMP"
echo "export/$NAME.zip"
