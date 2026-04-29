# Jacobs Internacional — Ambiente Staging

**Criado em:** 29/04/2026  
**Responsável:** Quantum Technology Agency

---

## Acesso ao Ambiente

| Campo | Valor |
|---|---|
| **URL Staging** | http://69.6.243.198 |
| **WP Admin** | http://69.6.243.198/wp-admin |
| **Site de Produção** | https://jacobscommunication.com |

---

## Servidor VPS (HostGator)

| Campo | Valor |
|---|---|
| **Provedor** | HostGator VPS |
| **IP** | 69.6.243.198 |
| **Hostname** | vps-15222746.vpsbr-15222746.vpshostgator.com.br |
| **OS** | Ubuntu 22.04.5 LTS |
| **RAM** | 3.8 GB |
| **Disco** | 99 GB (85 GB livres) |
| **SSH** | `ssh -p 22022 root@69.6.243.198` |
| **Usuário SSH** | root |
| **Porta SSH** | 22022 |

---

## Stack Instalada

| Componente | Versão |
|---|---|
| Nginx | 1.18.0 |
| PHP-FPM | 8.2.30 |
| MySQL | 8.0.45 |
| WP-CLI | 2.12.0 |

### Extensões PHP instaladas
`php8.2-fpm` · `php8.2-mysql` · `php8.2-curl` · `php8.2-gd` · `php8.2-mbstring`  
`php8.2-xml` · `php8.2-zip` · `php8.2-intl` · `php8.2-bcmath` · `php8.2-imagick`

---

## Banco de Dados (MySQL)

| Campo | Valor |
|---|---|
| **Banco** | jacobs_staging |
| **Usuário** | jacobs_user |
| **Senha** | Jacobs@Stag1ng2026 |
| **Host** | localhost |
| **Porta** | 3306 |
| **Charset** | utf8mb4 / utf8mb4_unicode_ci |

---

## WordPress

| Campo | Valor |
|---|---|
| **Diretório raiz** | `/var/www/jacobs/public_html` |
| **wp-config.php** | `/var/www/jacobs/public_html/wp-config.php` |
| **Prefixo das tabelas** | `wp_` |
| **Permissões** | `www-data:www-data` |

---

## Nginx

| Campo | Valor |
|---|---|
| **Config** | `/etc/nginx/sites-available/jacobs` |
| **Symlink** | `/etc/nginx/sites-enabled/jacobs` |
| **Porta** | 80 |
| **PHP socket** | `unix:/run/php/php8.2-fpm.sock` |
| **Upload máximo** | 128 MB |

---

## Backups Utilizados na Criação

| Arquivo | Tamanho | Origem |
|---|---|---|
| `public_html.zip` | 67 MB | Arquivos WordPress do site de produção |
| `dbjabs (1).sql` | 35 MB | Dump do banco de dados de produção |

Arquivos enviados para: `/var/www/jacobs/` no VPS.

---

## Comandos Úteis

```bash
# Acessar o servidor
ssh -p 22022 root@69.6.243.198

# Reiniciar serviços
systemctl restart nginx
systemctl restart php8.2-fpm
systemctl restart mysql

# WP-CLI (sempre com --allow-root)
wp --info --allow-root --path=/var/www/jacobs/public_html

# Verificar logs Nginx
tail -f /var/log/nginx/error.log

# Novo search-replace (ex: trocar URL)
wp search-replace 'URL_ANTIGA' 'URL_NOVA' --path=/var/www/jacobs/public_html --allow-root --all-tables
```

---

## Observações

- O ambiente staging **não possui SSL** — acesso apenas via HTTP
- Plugins de cache e SEO devem ser **desativados** no wp-admin para evitar indexação
- Qualquer alteração validada aqui deve ser replicada manualmente no site de produção (`jacobscommunication.com`)
- O VPS também hospeda a plataforma da Quantum Technology Agency (EC2 separado — este VPS é exclusivo para staging de clientes)
