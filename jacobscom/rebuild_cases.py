"""
Reconstrói a página Cases of Success:
- Remove os 3 cases editoriais (L'Oréal, Burger King, Lancôme)
- Adiciona grid de 12 logos de marcas parceiras
- Logos disponíveis no WP: Loreal.png (130), Lancome.png (128)
- Logos faltantes: serão adicionados via Figma após rate limit limpar
"""
import paramiko
import json
import os
import random
import string

VPS_HOST = "69.6.243.198"
VPS_PORT = 22022
VPS_USER = "root"
VPS_KEY = os.path.expanduser("~\\.ssh\\id_ed25519")

os.chdir(r"C:\Users\HP\Desktop\DESENVOLVIMENTO\CLIENTES\JACOBS\JACOBS INTERNACIONAL")

BASE_URL = "https:\\/\\/jacobscommunication.com\\/wp-content\\/uploads"

def rand_id(length=7):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

def get_client():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(VPS_HOST, port=VPS_PORT, username=VPS_USER, key_filename=VPS_KEY, timeout=15)
    return client

def run(client, cmd):
    _, stdout, stderr = client.exec_command(cmd)
    return stdout.read().decode(), stderr.read().decode()

# Carrega o JSON atual
with open("jacobscom/elementor_cases.json", "r", encoding="utf-8") as f:
    raw = f.read()

data = json.loads(raw)

# IDs das seções a MANTER
KEEP_IDS = {"5eac04e", "c945344", "84252f9", "9dba2cc"}

# Filtrar: manter só as seções desejadas
kept = [section for section in data if section["id"] in KEEP_IDS]

print(f"Seções mantidas: {len(kept)}")
for s in kept:
    print(f"  [{s['id']}] - elementos: {len(s.get('elements', []))}")

# Criar grid de 12 logos de marcas
# Logos já no WP: loreal (ID 130), lancome (ID 128)
# Os outros precisam ser carregados do Figma. Por ora: placeholders como imagem com alt text
# Estrutura: 4 colunas x 3 linhas usando grid Elementor

brands = [
    {"name": "L'OREAL",       "wp_id": 130, "file": "2025\\/07\\/Loreal.png"},
    {"name": "LANCOME",       "wp_id": 128, "file": "2025\\/07\\/Lancome.png"},
    {"name": "CROCS",         "wp_id": None, "file": None},
    {"name": "ESTÉE LAUDER",  "wp_id": None, "file": None},
    {"name": "KIKO",          "wp_id": None, "file": None},
    {"name": "GARNIER",       "wp_id": None, "file": None},
    {"name": "MATTEL",        "wp_id": None, "file": None},
    {"name": "TOO FACED",     "wp_id": None, "file": None},
    {"name": "M.A.C",         "wp_id": None, "file": None},
    {"name": "LG",            "wp_id": None, "file": None},
    {"name": "PANTENE",       "wp_id": None, "file": None},
    {"name": "KYLIE",         "wp_id": None, "file": None},
]

# Criar widgets para cada logo
def make_logo_item(brand):
    """Cria um container com widget de imagem para cada logo"""
    if brand["wp_id"]:
        # Logo já existe no WP
        image_widget = {
            "id": rand_id(),
            "elType": "widget",
            "settings": {
                "image": {
                    "url": f"{BASE_URL}\\/{brand['file']}",
                    "id": brand["wp_id"],
                    "size": "",
                    "alt": brand["name"],
                    "source": "library"
                },
                "image_size": "full",
                "align": "center",
                "width": {"unit": "px", "size": 180, "sizes": []},
                "opacity": {"unit": "px", "size": 0.85, "sizes": []},
                "opacity_hover": {"unit": "px", "size": 1, "sizes": []},
                "_css_classes": "brand-logo-item"
            },
            "elements": [],
            "widgetType": "image"
        }
    else:
        # Placeholder: texto do nome da marca (será substituído pelos logos do Figma)
        image_widget = {
            "id": rand_id(),
            "elType": "widget",
            "settings": {
                "title": brand["name"],
                "align": "center",
                "typography_typography": "custom",
                "typography_font_family": "Lexend",
                "typography_font_size": {"unit": "px", "size": 20, "sizes": []},
                "typography_font_weight": "500",
                "title_color": "#04083A",
                "_css_classes": "brand-logo-placeholder"
            },
            "elements": [],
            "widgetType": "heading"
        }

    return {
        "id": rand_id(),
        "elType": "container",
        "settings": {
            "content_width": "full",
            "flex_justify_content": "center",
            "flex_align_items": "center",
            "padding": {"unit": "px", "top": "20", "right": "20", "bottom": "20", "left": "20", "isLinked": True}
        },
        "elements": [image_widget],
        "isInner": True
    }

# Criar grid de logos (4 colunas x 3 linhas)
logo_grid_container = {
    "id": rand_id(),
    "elType": "container",
    "settings": {
        "container_type": "grid",
        "presetTitle": "Grade",
        "presetIcon": "eicon-container-grid",
        "content_width": "full",
        "boxed_width": {"unit": "px", "size": 1280, "sizes": []},
        "grid_columns_grid": {"unit": "fr", "size": 4, "sizes": []},
        "grid_columns_grid_tablet": {"unit": "fr", "size": 3, "sizes": []},
        "grid_columns_grid_mobile": {"unit": "fr", "size": 2, "sizes": []},
        "grid_rows_grid": {"unit": "fr", "size": 1, "sizes": []},
        "grid_gaps": {"column": "0", "row": "0", "isLinked": True, "unit": "px"},
        "background_background": "classic",
        "background_color": "#FFFFFF",
        "margin": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
        "padding": {"unit": "px", "top": "60", "right": "40", "bottom": "60", "left": "40", "isLinked": False},
        "padding_mobile": {"unit": "px", "top": "40", "right": "15", "bottom": "40", "left": "15", "isLinked": False},
    },
    "elements": [make_logo_item(brand) for brand in brands],
    "isInner": False
}

# Montar nova estrutura da página
# Ordem: banner, frase, título CASES, grid logos, CTA
new_data = []
for section_id in ["5eac04e", "c945344", "84252f9"]:
    matching = next((s for s in kept if s["id"] == section_id), None)
    if matching:
        new_data.append(matching)

new_data.append(logo_grid_container)

# Adicionar CTA no final
cta = next((s for s in kept if s["id"] == "9dba2cc"), None)
if cta:
    new_data.append(cta)

print(f"\nNova estrutura: {len(new_data)} seções")
for s in new_data:
    print(f"  [{s['id']}] {s['elType']}")

# Salvar novo JSON
new_json = json.dumps(new_data, ensure_ascii=False)
with open("jacobscom/elementor_cases_new.json", "w", encoding="utf-8") as f:
    f.write(new_json)

print(f"\nNovo JSON salvo ({len(new_json)} chars)")

# Fazer backup do original no VPS
client = get_client()
print("\n=== Fazendo backup do Elementor data original ===")
out, err = run(client, """mysql -u jacobs_user -p'Jacobs@Stag1ng2026' jacobs_staging -e "INSERT INTO wp_postmeta (post_id, meta_key, meta_value) SELECT post_id, '_elementor_data_backup_cases', meta_value FROM wp_postmeta WHERE post_id=673 AND meta_key='_elementor_data';" 2>/dev/null""")
print(f"Backup: {out.strip() or 'OK'} {err.strip() if err else ''}")

# Upload do novo JSON para o VPS e atualizar DB
print("\n=== Enviando novo JSON para VPS ===")
sftp = client.open_sftp()
sftp.put("jacobscom/elementor_cases_new.json", "/tmp/elementor_cases_new.json")
sftp.close()
print("Arquivo enviado")

print("\n=== Atualizando banco de dados ===")
update_cmd = """mysql -u jacobs_user -p'Jacobs@Stag1ng2026' jacobs_staging -e "UPDATE wp_postmeta SET meta_value = LOAD_FILE('/tmp/elementor_cases_new.json') WHERE post_id=673 AND meta_key='_elementor_data';" 2>/dev/null"""
out, err = run(client, update_cmd)
print(f"Update: {out.strip() or 'OK'} {err.strip() if err else ''}")

# Verificar se update funcionou
out2, _ = run(client, """mysql -u jacobs_user -p'Jacobs@Stag1ng2026' jacobs_staging -e "SELECT LENGTH(meta_value) FROM wp_postmeta WHERE post_id=673 AND meta_key='_elementor_data';" 2>/dev/null""")
print(f"Tamanho novo JSON no DB: {out2.strip()}")

# Flushar cache Elementor
print("\n=== Flushando cache Elementor ===")
out3, err3 = run(client, "wp --path=/var/www/jacobs/public_html --allow-root elementor flush-css 2>&1")
print(out3.strip() or err3.strip() or "OK")

out4, err4 = run(client, "wp --path=/var/www/jacobs/public_html --allow-root cache flush 2>&1")
print(out4.strip() or err4.strip() or "OK")

client.close()
print("\n=== Feito! Verificar: http://69.6.243.198/cases-of-success/ ===")
