#!/usr/bin/env python3
"""
Update home creators image using all-PHP approach on VPS.
Media was already imported as ID 1392.
"""
import paramiko
import os

SSH_HOST = '69.6.243.198'
SSH_PORT = 22022
SSH_USER = 'root'
SSH_KEY  = r'C:\Users\HP\.ssh\id_ed25519'

HOME_POST_ID = 8
OLD_MEDIA_ID = 115
NEW_MEDIA_ID = 1392
NEW_URL = 'http://69.6.243.198/wp-content/uploads/2025/07/fotos_group_new.png'
WP_CLI = '/usr/local/bin/wp --path=/var/www/jacobs/public_html --allow-root'

PHP = r"""<?php
require_once '/var/www/jacobs/public_html/wp-load.php';
global $wpdb;

$post_id   = 8;
$old_id    = 115;
$new_id    = 1392;
$new_url   = 'http://69.6.243.198/wp-content/uploads/2025/07/fotos_group_new.png';

// Get current JSON
$raw = $wpdb->get_var($wpdb->prepare(
    "SELECT meta_value FROM {$wpdb->postmeta} WHERE post_id=%d AND meta_key='_elementor_data' LIMIT 1",
    $post_id
));
if (!$raw) { die("ERROR: no data\n"); }

$data = json_decode($raw, true);
if (!$data) { die("ERROR: json_decode failed: " . json_last_error_msg() . "\n"); }

// Walk and update
$count = 0;
array_walk_recursive($data, function(&$val, $key) use ($old_id, $new_id, $new_url, &$count) {
    // This won't work for nested arrays directly, use iterator instead
});

// Recursive update
function update_image(&$arr, $old_id, $new_id, $new_url, &$count) {
    if (!is_array($arr)) return;
    $settings = &$arr['settings'] ?? null;
    if ($settings && isset($settings['image']['id']) && (int)$settings['image']['id'] === $old_id) {
        $settings['image']['id']  = $new_id;
        $settings['image']['url'] = $new_url;
        $count++;
        echo "  Updated widget: id=" . $arr['id'] . "\n";
    }
    foreach (['elements', 'content', 'children'] as $key) {
        if (isset($arr[$key]) && is_array($arr[$key])) {
            foreach ($arr[$key] as &$child) {
                update_image($child, $old_id, $new_id, $new_url, $count);
            }
        }
    }
}

foreach ($data as &$section) {
    update_image($section, $old_id, $new_id, $new_url, $count);
}

echo "Total updated: $count\n";
if ($count === 0) {
    // Debug: show all image IDs in the JSON
    function find_images(&$arr, $depth=0) {
        if (!is_array($arr)) return;
        if (isset($arr['settings']['image']['id'])) {
            echo str_repeat('  ', $depth) . "widget=" . ($arr['id'] ?? '?') . " image_id=" . $arr['settings']['image']['id'] . "\n";
        }
        foreach (['elements', 'content', 'children'] as $key) {
            if (isset($arr[$key]) && is_array($arr[$key])) {
                foreach ($arr[$key] as &$child) {
                    find_images($child, $depth+1);
                }
            }
        }
    }
    foreach ($data as &$section) { find_images($section); }
    die("ERROR: no widget updated\n");
}

// Write back via $wpdb->update
$new_json = json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
$result = $wpdb->update(
    $wpdb->postmeta,
    array('meta_value' => $new_json),
    array('post_id' => $post_id, 'meta_key' => '_elementor_data'),
    array('%s'),
    array('%d', '%s')
);

if ($result === false) {
    die("ERROR: DB update failed: " . $wpdb->last_error . "\n");
}
echo "DB update OK: rows=$result\n";
"""

def ssh_run(client, cmd):
    _, stdout, stderr = client.exec_command(cmd)
    out = stdout.read().decode().strip()
    err = stderr.read().decode().strip()
    return out, err

key = paramiko.Ed25519Key.from_private_key_file(SSH_KEY)
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(SSH_HOST, port=SSH_PORT, username=SSH_USER, pkey=key)
print("Connected.")

# Upload PHP script
sftp = client.open_sftp()
with sftp.open('/tmp/update_creators.php', 'w') as f:
    f.write(PHP)
sftp.close()

# Run PHP
out, err = ssh_run(client, 'php8.2 /tmp/update_creators.php 2>&1')
print(f"PHP output:\n{out}")
if err:
    print(f"PHP stderr: {err}")

# Flush Elementor CSS
out2, err2 = ssh_run(client, f'{WP_CLI} elementor flush-css 2>&1')
print(f"Flush CSS: {out2}")

client.close()
print("\nDone.")
