#!/usr/bin/env bash
# Prépare les données OSRM (profil voiture, algorithme MLD) pour une région Geofabrik.
# Usage : OSRM_REGION=europe/france/ile-de-france ./osrm/prepare.sh
# Données © contributeurs OpenStreetMap, licence ODbL. Prévoir ~8 Go de RAM pour l'Île-de-France,
# ~40 Go et plusieurs heures pour la France entière.
set -euo pipefail
cd "$(dirname "$0")"
REGION="${OSRM_REGION:-europe/france/ile-de-france}"
IMAGE=ghcr.io/project-osrm/osrm-backend:v26.4.0
mkdir -p data
curl -fL --retry 3 -o data/region.osm.pbf "https://download.geofabrik.de/${REGION}-latest.osm.pbf"
docker run --rm -v "$PWD/data:/data" "$IMAGE" osrm-extract -p /opt/car.lua /data/region.osm.pbf
docker run --rm -v "$PWD/data:/data" "$IMAGE" osrm-partition /data/region.osrm
docker run --rm -v "$PWD/data:/data" "$IMAGE" osrm-customize /data/region.osrm
echo "Données OSRM prêtes dans osrm/data. Relancez : docker compose up -d osrm vroom"
