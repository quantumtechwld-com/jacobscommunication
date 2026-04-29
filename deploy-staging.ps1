# =============================================================================
# deploy-staging.ps1 — Jacobs Internacional
# Sincroniza tema/plugins do repositório com o VPS staging via SCP + SSH
# Uso: .\deploy-staging.ps1
# =============================================================================

$VPS_IP   = "69.6.243.198"
$VPS_PORT = "22022"
$VPS_USER = "root"
$REMOTE_PATH = "/var/www/jacobs/public_html"

# Diretórios a sincronizar (dentro de wp-content/)
$SYNC_DIRS = @("themes", "plugins")

Write-Host "================================================" -ForegroundColor Cyan
Write-Host " Deploy Staging — Jacobs Internacional"          -ForegroundColor Cyan
Write-Host " Destino: ${VPS_USER}@${VPS_IP}:${REMOTE_PATH}" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan

# Verifica se está na raiz correta
if (-not (Test-Path ".\wp-content")) {
    Write-Host "ERRO: Execute este script na pasta raiz do WordPress local." -ForegroundColor Red
    exit 1
}

$password = Read-Host -Prompt "Senha SSH do VPS" -AsSecureString
$plainPassword = [Runtime.InteropServices.Marshal]::PtrToStringAuto(
    [Runtime.InteropServices.Marshal]::SecureStringToBSTR($password)
)

foreach ($dir in $SYNC_DIRS) {
    $localPath = ".\wp-content\$dir"
    if (Test-Path $localPath) {
        Write-Host ""
        Write-Host ">>> Enviando wp-content/$dir ..." -ForegroundColor Yellow

        # Compacta e envia via SCP
        $zipFile = "$env:TEMP\jacobs-$dir.zip"
        Compress-Archive -Path "$localPath\*" -DestinationPath $zipFile -Force

        $scpCmd = "scp -P $VPS_PORT -o StrictHostKeyChecking=no `"$zipFile`" ${VPS_USER}@${VPS_IP}:/tmp/jacobs-$dir.zip"
        Invoke-Expression $scpCmd

        # Extrai no servidor e ajusta permissões
        $remoteCmd = "mkdir -p $REMOTE_PATH/wp-content/$dir && unzip -o /tmp/jacobs-$dir.zip -d $REMOTE_PATH/wp-content/$dir/ && chown -R www-data:www-data $REMOTE_PATH/wp-content/$dir && rm /tmp/jacobs-$dir.zip"
        ssh -p $VPS_PORT -o StrictHostKeyChecking=no "${VPS_USER}@${VPS_IP}" $remoteCmd

        Remove-Item $zipFile -Force
        Write-Host "    OK — $dir sincronizado." -ForegroundColor Green
    } else {
        Write-Host "AVISO: wp-content/$dir não encontrado, pulando." -ForegroundColor DarkYellow
    }
}

# Flush de cache
Write-Host ""
Write-Host ">>> Limpando cache WordPress..." -ForegroundColor Yellow
ssh -p $VPS_PORT -o StrictHostKeyChecking=no "${VPS_USER}@${VPS_IP}" `
    "wp cache flush --path=$REMOTE_PATH --allow-root ; wp rewrite flush --path=$REMOTE_PATH --allow-root"

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host " Deploy concluído!"                               -ForegroundColor Green
Write-Host " Staging: http://$VPS_IP"                        -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Green
