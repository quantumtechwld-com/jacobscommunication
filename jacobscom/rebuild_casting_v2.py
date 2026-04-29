#!/usr/bin/env python3
"""
Rebuild casting page v2 - pixel perfect Figma match
Estrutura: Banner + HTML (filter + USA + Brazil) + CTA (Elementor secao)
"""
import json
import paramiko
import os

HOST = "69.6.243.198"
PORT = 22022
USER = "root"
KEY_PATH = r"C:\Users\HP\.ssh\id_ed25519"
POST_ID = 1390
WP_PATH = "/var/www/jacobs/public_html"
DB_NAME = "jacobs_staging"
DB_USER = "jacobs_user"
DB_PASS = "Jacobs@Stag1ng2026"

# ─── SSH helper ────────────────────────────────────────────────────────────────
def ssh_connect():
    k = paramiko.Ed25519Key.from_private_key_file(KEY_PATH)
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, PORT, USER, pkey=k)
    return c

# ─── Creator data ──────────────────────────────────────────────────────────────
def initials(name):
    p = name.split()
    return (p[0][0] + p[1][0]).upper() if len(p) >= 2 else name[:2].upper()

# USA grid: 4 columns
CREATORS_USA = [
    {"name": "Camilli Brito",    "cat": "beauty",           "photo": None},
    {"name": "Julia Petrarca",   "cat": "lifestyle",        "photo": None},
    {"name": "Fabiana Lima",     "cat": "fitness",          "photo": None},
    {"name": "Martha Sachser",   "cat": "entrepreneurship", "photo": None},
    {"name": "Marcela Regina",   "cat": "fashion",          "photo": None},
    {"name": "Marina Gregory",   "cat": "beauty",
     "photo": "http://69.6.243.198/wp-content/uploads/2025/07/Marina-Gregory.png"},
    {"name": "Pamela Lima",      "cat": "lifestyle",        "photo": None},
]

# Brazil grid: 6 columns
CREATORS_BRAZIL = [
    {"name": "Amanda Camolesi",  "cat": "lifestyle",        "photo": None},
    {"name": "Ariel Tellez",     "cat": "fitness",          "photo": None},
    {"name": "Bea Azevedo",      "cat": "beauty",           "photo": None},
    {"name": "Becca Olina",      "cat": "fashion",          "photo": None},
    {"name": "Bianca Bueno",     "cat": "beauty",           "photo": None},
    {"name": "Bia Oliveira",     "cat": "lifestyle",        "photo": None},
    {"name": "Bruna Moreira",    "cat": "diversity",        "photo": None},
    {"name": "Camila Nunes",     "cat": "hair",             "photo": None},
    {"name": "Carol Zenzeluk",   "cat": "beauty",           "photo": None},
    {"name": "Dailane do Carmo", "cat": "diversity",        "photo": None},
    {"name": "Dandara Barbosa",  "cat": "lifestyle",        "photo": None},
    {"name": "Dani Soarez",      "cat": "fashion",          "photo": None},
    {"name": "Marina Gregory",   "cat": "beauty",
     "photo": "http://69.6.243.198/wp-content/uploads/2025/07/Marina-Gregory.png"},
    {"name": "Marina Rodrigues", "cat": "fashion",
     "photo": "http://69.6.243.198/wp-content/uploads/2025/07/Marina_Rodrigues.png"},
    {"name": "Matheus Freire",   "cat": "humor",
     "photo": "http://69.6.243.198/wp-content/uploads/2025/07/Matheus-Freire.png"},
    {"name": "Nath Nogueira",    "cat": "lifestyle",
     "photo": "http://69.6.243.198/wp-content/uploads/2025/07/Nathalia-Nogueira.png"},
    {"name": "Nathalla Gois",    "cat": "fitness",
     "photo": "http://69.6.243.198/wp-content/uploads/2025/07/Nathalla-Gois.png"},
]

# ─── SVG icons (inline, white fill) ───────────────────────────────────────────
IG_SVG = (
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="white" '
    'xmlns="http://www.w3.org/2000/svg">'
    '<path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 '
    '4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 '
    '4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07'
    '-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058'
    '-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 '
    '1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c'
    '-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 '
    '1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 '
    '2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 '
    '3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28'
    '.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617'
    '-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0'
    '-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 '
    '6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4'
    '-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm'
    '6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c'
    '.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>'
)

TT_SVG = (
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="white" '
    'xmlns="http://www.w3.org/2000/svg">'
    '<path d="M19.59 6.69a4.83 4.83 0 0 1-3.77-4.25V2h-3.45v13.67a2.89 '
    '2.89 0 0 1-2.88 2.5 2.89 2.89 0 0 1-2.89-2.89 2.89 2.89 0 0 1 '
    '2.89-2.89c.28 0 .54.04.79.1V9.01a6.33 6.33 0 0 0-.79-.05 6.34 6.34 '
    '0 0 0-6.34 6.34 6.34 6.34 0 0 0 6.34 6.34 6.34 6.34 0 0 0 '
    '6.33-6.34V8.83a8.27 8.27 0 0 0 4.84 1.56V6.93a4.85 4.85 0 0 '
    '1-1.07-.24z"/></svg>'
)

# ─── Card HTML ─────────────────────────────────────────────────────────────────
def card(c):
    init = initials(c["name"])
    cat  = c["cat"]
    if c["photo"]:
        av = (f'<div class="jc-av">'
              f'<img src="{c["photo"]}" alt="{c["name"]}" loading="lazy">'
              f'</div>')
    else:
        av = (f'<div class="jc-av jc-av-init" aria-hidden="true">'
              f'<span>{init}</span>'
              f'</div>')
    return (
        f'<div class="jc-c" data-cat="{cat}">'
        f'{av}'
        f'<p class="jc-cn">{c["name"]}</p>'
        f'<div class="jc-cl">'
        f'<a href="https://jacobscomunicacao.com" class="jc-si ig" '
        f'   target="_blank" rel="noopener noreferrer" '
        f'   aria-label="Instagram de {c["name"]}">{IG_SVG}</a>'
        f'<a href="https://jacobscomunicacao.com" class="jc-si tt" '
        f'   target="_blank" rel="noopener noreferrer" '
        f'   aria-label="TikTok de {c["name"]}">{TT_SVG}</a>'
        f'</div>'
        f'</div>'
    )

# ─── Full HTML widget content ──────────────────────────────────────────────────
def build_html():
    usa_cards = "".join(card(c) for c in CREATORS_USA)
    bra_cards = "".join(card(c) for c in CREATORS_BRAZIL)

    css = """
<style>
.jc-casting{font-family:'Lexend',sans-serif}
/* ── filter section ── */
.jc-fs{padding:48px 40px 32px;background:#fff;text-align:center}
.jc-fl{font-size:15px;font-weight:500;color:#04083A;margin:0 0 16px;
       display:block;font-family:'Lexend',sans-serif}
.jc-fr{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;
       max-width:960px;margin:0 auto}
.jc-filter-btn{
  padding:9px 22px;border-radius:50px;
  border:1.5px solid #04083A;background:transparent;
  color:#04083A;font-family:'Lexend',sans-serif;
  font-size:13px;font-weight:400;cursor:pointer;
  transition:background .2s,color .2s,border-color .2s;line-height:1}
.jc-filter-btn:hover,.jc-filter-btn.active{
  background:#CE26A1;border-color:#CE26A1;color:#fff}
/* ── team heading bar ── */
.jc-th{
  background:linear-gradient(90deg,#0088A0 0%,#04083A 100%);
  text-align:center;padding:22px 20px;color:#fff;
  font-family:'Lexend',sans-serif;font-size:26px;font-weight:700;
  margin:0;display:block;width:100%;box-sizing:border-box}
/* ── grid wrapper ── */
.jc-gs{padding:50px 40px;background:#fff}
.jc-gc{max-width:1240px;margin:0 auto}
/* USA: 4 cols, Brazil: 6 cols */
.jc-grid-usa{display:grid;grid-template-columns:repeat(4,1fr);gap:44px 28px}
.jc-grid-bra{display:grid;grid-template-columns:repeat(6,1fr);gap:44px 20px}
@media(max-width:1100px){
  .jc-grid-usa{grid-template-columns:repeat(3,1fr)}
  .jc-grid-bra{grid-template-columns:repeat(4,1fr)}}
@media(max-width:767px){
  .jc-grid-usa,.jc-grid-bra{grid-template-columns:repeat(2,1fr)}
  .jc-fs{padding:32px 20px 24px}
  .jc-gs{padding:32px 16px}}
/* ── creator card ── */
.jc-c{text-align:center}
.jc-c.hidden{display:none!important}
.jc-av{
  width:150px;height:150px;border-radius:50%;
  overflow:hidden;margin:0 auto 12px;background:#eee}
.jc-av img{width:100%;height:100%;object-fit:cover;display:block}
.jc-av-init{
  background:linear-gradient(135deg,#0088A0 0%,#04083A 100%);
  display:flex;align-items:center;justify-content:center}
.jc-av-init span{
  color:#fff;font-size:36px;font-weight:700;
  font-family:'Lexend',sans-serif;line-height:1;user-select:none}
.jc-cn{
  font-size:14px;font-weight:600;color:#04083A;
  margin:0 0 8px;line-height:1.3;font-family:'Lexend',sans-serif}
.jc-cl{display:flex;gap:7px;justify-content:center}
.jc-si{
  width:30px;height:30px;border-radius:50%;
  display:flex;align-items:center;justify-content:center;
  text-decoration:none;flex-shrink:0;transition:opacity .2s}
.jc-si:hover{opacity:.75}
.jc-si.ig{background:#CE26A1}
.jc-si.tt{background:#CE26A1}
</style>
"""

    filter_btns = """
<button class="jc-filter-btn active" data-filter="all">All</button>
<button class="jc-filter-btn" data-filter="beauty">Beauty</button>
<button class="jc-filter-btn" data-filter="diversity">Diversity</button>
<button class="jc-filter-btn" data-filter="entrepreneurship">Entrepreneurship</button>
<button class="jc-filter-btn" data-filter="fashion">Fashion</button>
<button class="jc-filter-btn" data-filter="fitness">Fitness</button>
<button class="jc-filter-btn" data-filter="hair">Hair</button>
<button class="jc-filter-btn" data-filter="humor">Humor</button>
<button class="jc-filter-btn" data-filter="lifestyle">Lifestyle</button>
<button class="jc-filter-btn" data-filter="makeup">Makeup</button>
<button class="jc-filter-btn" data-filter="motherhood">Motherhood</button>
<button class="jc-filter-btn" data-filter="self-care">Self-care</button>
""".strip()

    js = """
<script>
(function(){
  var btns  = document.querySelectorAll('.jc-filter-btn');
  var cards = document.querySelectorAll('.jc-c');
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      btns.forEach(function(x){ x.classList.remove('active'); });
      this.classList.add('active');
      var f = this.dataset.filter;
      cards.forEach(function(c){
        if(f === 'all' || c.dataset.cat === f){
          c.classList.remove('hidden');
        } else {
          c.classList.add('hidden');
        }
      });
    });
  });
})();
</script>
""".strip()

    return (
        css +
        f'<div class="jc-casting">'
        f'<div class="jc-fs">'
        f'<span class="jc-fl">Filter by:</span>'
        f'<div class="jc-fr">{filter_btns}</div>'
        f'</div>'
        f'<div class="jc-th">Meet #TeamJacobsUSA</div>'
        f'<div class="jc-gs"><div class="jc-gc">'
        f'<div class="jc-grid-usa">{usa_cards}</div>'
        f'</div></div>'
        f'<div class="jc-th">Meet #TeamJacobsBrazil</div>'
        f'<div class="jc-gs"><div class="jc-gc">'
        f'<div class="jc-grid-bra">{bra_cards}</div>'
        f'</div></div>'
        f'</div>'
        + js
    )

# ─── Build Elementor JSON ─────────────────────────────────────────────────────
def build_elementor_json():
    html_content = build_html()

    # Section 1: Banner
    # - hero-esferas.webp background (ID 22) + dark overlay
    # - JC logo image centered
    # - "JACOBS COMMUNICATION" heading
    banner = {
        "id": "c6e48ef",
        "elType": "container",
        "settings": {
            "flex_direction": "column",
            "content_width": "full",
            "boxed_width": {"unit": "vw", "size": 100, "sizes": []},
            "min_height": {"unit": "px", "size": 610, "sizes": []},
            "flex_justify_content": "center",
            "flex_align_items": "center",
            "flex_gap": {"column": "0", "row": "16", "isLinked": False, "unit": "px", "size": 16},
            "background_background": "classic",
            "background_image": {
                "url": "http://69.6.243.198/wp-content/uploads/2025/07/hero-bg.webp",
                "id": 21, "size": "", "alt": "", "source": "library"
            },
            "background_repeat": "no-repeat",
            "background_size": "cover",
            "background_position": "center center",

            "margin": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
            "padding": {"unit": "px", "top": "80", "right": "0", "bottom": "80", "left": "0", "isLinked": False},
        },
        "elements": [
            # hero-esferas.webp — decorative spheres overlay (full width, absolute)
            {
                "id": "esferas01",
                "elType": "widget",
                "widgetType": "image",
                "settings": {
                    "image": {
                        "url": "http://69.6.243.198/wp-content/uploads/2025/07/hero-esferas.webp",
                        "id": 22, "size": "", "alt": "", "source": "library"
                    },
                    "image_size": "full",
                    "align": "center",
                    "_position": "absolute",
                    "_offset_x": {"unit": "px", "size": 0, "sizes": []},
                    "_offset_y": {"unit": "px", "size": 0, "sizes": []},
                    "width": {"unit": "%", "size": 100, "sizes": []},
                    "_css_classes": "banner-esferas"
                },
                "elements": []
            },
            # JC logo — centered, fixed width 140px
            {
                "id": "c69ad21",
                "elType": "widget",
                "widgetType": "image",
                "settings": {
                    "image": {
                        "url": "https://jacobscommunication.com/wp-content/uploads/2025/07/jacobs-logo.webp",
                        "id": 24, "size": "", "alt": "", "source": "library"
                    },
                    "image_size": "full",
                    "align": "center",
                    "width": {"unit": "px", "size": 140, "sizes": []},
                    "width_tablet": {"unit": "px", "size": 120, "sizes": []},
                    "width_mobile": {"unit": "px", "size": 100, "sizes": []},
                },
                "elements": []
            },
            # "JACOBS COMMUNICATION" heading
            {
                "id": "jctxt01",
                "elType": "widget",
                "widgetType": "heading",
                "settings": {
                    "title": "JACOBS COMMUNICATION",
                    "header_size": "p",
                    "align": "center",
                    "title_color": "#FFFFFF",
                    "typography_typography": "custom",
                    "typography_font_family": "Lexend",
                    "typography_font_size": {"unit": "px", "size": 15, "sizes": []},
                    "typography_font_weight": "300",
                    "typography_letter_spacing": {"unit": "px", "size": 7, "sizes": []},
                    "typography_text_transform": "uppercase",
                },
                "elements": []
            }
        ],
        "isInner": False
    }

    # Section 2: HTML content (filter + USA + Brazil grids)
    content_section = {
        "id": "castingsec",
        "elType": "container",
        "settings": {
            "content_width": "full",
            "background_background": "classic",
            "background_color": "#ffffff",
            "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
            "margin": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
        },
        "elements": [
            {
                "id": "castinghtml",
                "elType": "widget",
                "widgetType": "html",
                "settings": {"html": html_content},
                "elements": []
            }
        ],
        "isInner": False
    }

    # Section 3: CTA — existing structure with updated button text
    cta_section = {
        "id": "0342a5a",
        "elType": "container",
        "settings": {
            "flex_direction": "column",
            "boxed_width": {"unit": "px", "size": 1280, "sizes": []},
            "min_height": {"unit": "px", "size": 217, "sizes": []},
            "flex_justify_content": "center",
            "flex_align_items": "center",
            "flex_gap": {"column": "0", "row": "30", "isLinked": False, "unit": "px", "size": 0},
            "background_background": "gradient",
            "background_color": "#0088A0",
            "background_color_b": "#040636",
            "background_gradient_angle": {"unit": "deg", "size": 90, "sizes": []},
            "margin": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
            "padding": {"unit": "px", "top": "50", "right": "20", "bottom": "50", "left": "20", "isLinked": False},
            "padding_mobile": {"unit": "px", "top": "40", "right": "10", "bottom": "40", "left": "10", "isLinked": False},
        },
        "elements": [
            {
                "id": "34daf04",
                "elType": "widget",
                "widgetType": "heading",
                "settings": {
                    "title": "Connecting Brands and Influencers",
                    "align": "center",
                    "title_color": "#FFFFFF",
                    "typography_typography": "custom",
                    "typography_font_family": "Lexend",
                    "typography_font_size": {"unit": "px", "size": 25, "sizes": []},
                    "typography_font_size_mobile": {"unit": "px", "size": 20, "sizes": []},
                    "typography_font_weight": "800",
                    "typography_text_transform": "uppercase",
                    "align_mobile": "center"
                },
                "elements": []
            },
            {
                "id": "28509e5",
                "elType": "widget",
                "widgetType": "button",
                "settings": {
                    "text": "TALK TO US",
                    "align": "center",
                    "typography_typography": "custom",
                    "typography_font_family": "Lexend",
                    "typography_font_size": {"unit": "px", "size": 18, "sizes": []},
                    "typography_font_weight": "400",
                    "typography_letter_spacing": {"unit": "px", "size": 2, "sizes": []},
                    "button_text_color": "#FFFFFF",
                    "background_color": "#CE26A1",
                    "hover_color": "#FFFFFF",
                    "button_background_hover_color": "#D646BB",
                    "border_radius": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
                    "text_padding": {"unit": "px", "top": "15", "right": "50", "bottom": "15", "left": "50", "isLinked": False},
                    "_element_width": "initial",
                    "_element_custom_width": {"unit": "px", "size": 320, "sizes": []},
                    "_flex_align_self_mobile": "center",
                    "__dynamic__": {
                        "link": '[elementor-tag id="26311d3" name="popup" settings="%7B%22popup%22%3A%22840%22%7D"]'
                    }
                },
                "elements": []
            }
        ],
        "isInner": False
    }

    return [banner, content_section, cta_section]


# ─── Upload and save ────────────────────────────────────────────────────────────
def save_to_wp(json_data):
    json_str = json.dumps(json_data, ensure_ascii=False, separators=(',', ':'))
    print(f"JSON size: {len(json_str):,} chars, {len(json_data)} sections")

    # Save JSON locally first
    local_path = r"C:\Users\HP\Desktop\DESENVOLVIMENTO\CLIENTES\JACOBS\JACOBS INTERNACIONAL\jacobscom\el_casting_v2.json"
    with open(local_path, "w", encoding="utf-8") as f:
        json.dump(json_data, f, ensure_ascii=False, indent=2)
    print(f"Saved locally: {local_path}")

    ssh = ssh_connect()
    sftp = ssh.open_sftp()

    # Upload JSON
    remote_json = "/tmp/casting_v2.json"
    sftp.put(local_path, remote_json)
    print(f"Uploaded to VPS: {remote_json}")

    # PHP script to save to DB
    php = r"""<?php
define('ABSPATH', '/var/www/jacobs/public_html/');
define('WPINC', 'wp-includes');
$_SERVER['HTTP_HOST'] = 'localhost';
$_SERVER['REQUEST_URI'] = '/';

require_once('/var/www/jacobs/public_html/wp-load.php');

global $wpdb;

$post_id   = 1390;
$json_path = '/tmp/casting_v2.json';
$json      = file_get_contents($json_path);

if (!$json) {
    die("ERROR: Could not read JSON file\n");
}

// Decode + re-encode to validate
$data = json_decode($json);
if (!$data) {
    die("ERROR: Invalid JSON - " . json_last_error_msg() . "\n");
}

$json_clean = json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);

// SAFE write via $wpdb->update (avoids sanitize filter)
$result = $wpdb->update(
    $wpdb->postmeta,
    array('meta_value' => $json_clean),
    array('post_id' => $post_id, 'meta_key' => '_elementor_data'),
    array('%s'),
    array('%d', '%s')
);

if ($result === false) {
    die("ERROR: DB update failed - " . $wpdb->last_error . "\n");
}

// Also update post_modified to bust any cache
$wpdb->update(
    $wpdb->posts,
    array('post_modified' => current_time('mysql'), 'post_modified_gmt' => current_time('mysql', 1)),
    array('ID' => $post_id),
    array('%s', '%s'),
    array('%d')
);

// Flush Elementor CSS
if (class_exists('\Elementor\Plugin')) {
    \Elementor\Plugin::$instance->files_manager->clear_cache();
}

// Clear WP object cache
clean_post_cache($post_id);
wp_cache_delete($post_id, 'post_meta');

// Verification
$check = $wpdb->get_var(
    $wpdb->prepare(
        "SELECT meta_value FROM {$wpdb->postmeta} WHERE post_id = %d AND meta_key = '_elementor_data'",
        $post_id
    )
);
$check_data = json_decode($check);
$count = is_array($check_data) ? count($check_data) : 0;

echo "OK: Updated post {$post_id}\n";
echo "Sections in DB: {$count}\n";
echo "DB meta_value length: " . strlen($check) . " chars\n";
?>"""

    remote_php = "/tmp/save_casting_v2.php"
    with sftp.open(remote_php, "w") as f:
        f.write(php)
    sftp.close()
    print("PHP script uploaded")

    # Execute PHP
    _, stdout, stderr = ssh.exec_command(
        f"php {remote_php} 2>&1"
    )
    out = stdout.read().decode()
    err = stderr.read().decode()
    ssh.close()

    print("\n── PHP Output ──────────────────────────────")
    print(out)
    if err:
        print("STDERR:", err)
    print("────────────────────────────────────────────")

    if "ERROR" in out or "Fatal" in out or "Warning" in out:
        print("⚠  Check output above for errors")
    else:
        print("✓ Done — visit http://69.6.243.198/casting/")


if __name__ == "__main__":
    print("Building casting page v2...")
    data = build_elementor_json()
    save_to_wp(data)
