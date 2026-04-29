<?php
/**
 * Theme functions and definitions
 *
 * @package HelloElementorChild
 */

/**
 * Load child theme css and optional scripts
 *
 * @return void
 */
function hello_elementor_child_enqueue_scripts() {
	wp_enqueue_style(
		'hello-elementor-child-style',
		get_stylesheet_directory_uri() . '/style.css',
		[
			'hello-elementor-theme-style',
		],
		'1.0.0'
	);
}
add_action( 'wp_enqueue_scripts', 'hello_elementor_child_enqueue_scripts', 20 );

/*** Controle de atualizações ***/
function remove_core_updates(){
global $wp_version;return(object) array('last_checked'=> time(),'version_checked'=> $wp_version,);
}
add_filter('pre_site_transient_update_core','remove_core_updates');
add_filter('pre_site_transient_update_plugins','remove_core_updates');
add_filter('pre_site_transient_update_themes','remove_core_updates');

/*** Desativa título das páginas ***/
function ele_disable_page_title( $return ) {
   return false;
}
add_filter( 'hello_elementor_page_title', 'ele_disable_page_title' );

/*** Restultado de Pesquisas ***/
add_filter( 'elementor/utils/get_the_archive_title','archive_callback' );
function archive_callback( $title ) {
 if ( is_search() ) { 
   return 'Your Custom Message Here: ' . get_search_query() ; 
 } 
   return $title; 
}

remove_action( 'wp_head', 'wp_generator' );

/*** Customizar Dashboard ***/
function fixed_menus() {
  remove_menu_page('edit.php?post_type=elementor_library');
  remove_menu_page('edit.php?post_type=acf-field-group');
}
add_action( 'admin_init', 'fixed_menus' );

add_filter('admin_menu', 'admin_menu_filter',500);
function admin_menu_filter(){
  remove_submenu_page( 'themes.php', 'theme-editor.php');
  remove_submenu_page( 'themes.php', 'install-required-plugins');
  remove_submenu_page( 'plugins.php', 'plugin-editor.php');	
}

/*** Lista plugins ***/
add_filter('all_plugins', 'hide_specific_plugins');
function hide_specific_plugins($plugins) {
    $plugins_to_hide = array(
        'advanced-custom-fields/acf.php',
    );

    foreach ($plugins_to_hide as $plugin) {
        if (isset($plugins[$plugin])) {
            unset($plugins[$plugin]);
        }
    }

    return $plugins;
}

/*** Desativa Gutemberg ***/
// Disable Gutenberg on the back end.
add_filter( 'use_block_editor_for_post', '__return_false' );

// Disable Gutenberg for widgets.
add_filter( 'use_widgets_block_editor', '__return_false' );

add_action( 'wp_enqueue_scripts', function() {
    // Remove CSS on the front end.
    wp_dequeue_style( 'wp-block-library' );

    // Remove Gutenberg theme.
    wp_dequeue_style( 'wp-block-library-theme' );

    // Remove inline global CSS on the front end.
    wp_dequeue_style( 'global-styles' );
}, 20 );
