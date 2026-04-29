#!/usr/bin/env bash
# =============================================================================
# deploy-staging.sh — Jacobs Internacional
# Sincroniza o tema/plugins do repositório com o VPS staging via rsync + SSH
# Uso: bash deploy-staging.sh
# =============================================================================
set -euo pipefail

# ── Configurações ─────────────────────────────────────────────────────────────
VPS_IP="69.6.243.198"
VPS_PORT="22022"
VPS_USER="root"
REMOTE_PATH="/var/www/jacobs/public_html"
WP_PATH="$REMOTE_PATH"

# Diretórios a sincronizar (relativos a wp-content/)
SYNC_DIRS=(
  "themes"
  "plugins"
)

# Arquivos a excluir do sync
RSYNC_EXCLUDE=(
  "--exclude=uploads/"
  "--exclude=cache/"
  "--exclude=*.log"
  "--exclude=.DS_Store"
  "--exclude=Thumbs.db"
)

echo "================================================"
echo " Deploy Staging — Jacobs Internacional"
echo " Destino: $VPS_USER@$VPS_IP:$REMOTE_PATH"
echo "================================================"

# ── Verifica se o diretório wp-content existe localmente ────────────────────
if [ ! -d "./wp-content" ]; then
  echo "ERRO: Diretório wp-content não encontrado."
  echo "Execute este script a partir da raiz do WordPress."
  exit 1
fi

# ── Sync dos diretórios ──────────────────────────────────────────────────────
for DIR in "${SYNC_DIRS[@]}"; do
  if [ -d "./wp-content/$DIR" ]; then
    echo ""
    echo ">>> Sincronizando wp-content/$DIR ..."
    rsync -avz --delete \
      "${RSYNC_EXCLUDE[@]}" \
      -e "ssh -p $VPS_PORT -o StrictHostKeyChecking=no" \
      "./wp-content/$DIR/" \
      "$VPS_USER@$VPS_IP:$REMOTE_PATH/wp-content/$DIR/"
  else
    echo "AVISO: wp-content/$DIR não encontrado, pulando."
  fi
done

# ── Ajusta permissões no servidor ────────────────────────────────────────────
echo ""
echo ">>> Ajustando permissões no servidor..."
ssh -p "$VPS_PORT" -o StrictHostKeyChecking=no "$VPS_USER@$VPS_IP" \
  "chown -R www-data:www-data $REMOTE_PATH/wp-content/themes $REMOTE_PATH/wp-content/plugins 2>/dev/null || true"

# ── Flush de cache WP ────────────────────────────────────────────────────────
echo ""
echo ">>> Limpando cache WordPress..."
ssh -p "$VPS_PORT" -o StrictHostKeyChecking=no "$VPS_USER@$VPS_IP" \
  "wp cache flush --path=$WP_PATH --allow-root ; wp rewrite flush --path=$WP_PATH --allow-root"

echo ""
echo "================================================"
echo " Deploy concluído!"
echo " Staging: http://$VPS_IP"
echo "================================================"
