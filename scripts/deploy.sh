#!/usr/bin/env bash
set -euo pipefail
echo "Render realiza el CD automáticamente al recibir cambios en la rama main."
echo "Verifica que el servicio esté vinculado al repositorio GitHub y que Auto-Deploy esté activo."
git push origin main
echo "Código enviado. Revisa Events/Deploys en el panel de Render."
