---
name: wordpress-sites
description: Build, customize, speed up, secure and troubleshoot WordPress sites, covering block themes and the Site Editor, child themes, custom blocks and plugins, WooCommerce basics, caching and Core Web Vitals, security hardening, backups, migrations, WP-CLI, and fixing errors like the white screen, critical error emails, 404s after moving and plugin conflicts. Use when someone runs a WordPress site, needs a WordPress customization or plugin, or has a WordPress problem.
---

# WordPress Sites

## 1. Get context

WordPress, PHP and theme versions (Tools → Site Health → Info), block theme vs. classic theme, page builder (Elementor, Divi) if any, active plugins, hosting type (managed, shared, VPS), and whether there's a staging site and recent backup. **Change things on staging or after a backup, not straight on production.**

## 2. Customizing the right way

- **Block themes**: Appearance → Editor (Site Editor) for templates, template parts, styles; `theme.json` for colours, typography and spacing settings.
- **Classic themes**: Customizer, widgets, and a **child theme** (block themes can have child themes too: `style.css` plus an optional `theme.json`) for code changes (never edit the parent theme; updates overwrite it). A child theme needs `style.css` with a `Template:` header and a `functions.php` that enqueues styles as required.
- Small code snippets go in a child theme's `functions.php` or a site-specific plugin (or a snippets plugin), not in core files.
- Custom functionality that should survive theme changes belongs in a **plugin**:
```php
<?php
/**
 * Plugin Name: Site Tweaks
 * Description: Small site-specific changes.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

add_filter( 'excerpt_length', fn() => 30 );
```
- Use WordPress APIs: hooks (actions/filters), `wp_enqueue_script/style`, `WP_Query`, the REST API, nonces + `current_user_can()` for any form or AJAX action, `sanitize_*` on input and `esc_*` on output, `$wpdb->prepare()` for custom SQL.
- Custom blocks: `npx @wordpress/create-block my-block`, built with `@wordpress/scripts`.

## 3. Speed

Measure (PageSpeed Insights, field data in Search Console). Usual wins: good hosting with PHP 8.x, page caching (host cache or a caching plugin), image optimization (WebP/AVIF, correct sizes, lazy-load below the fold, not the hero image), audit plugins and remove heavy or unused ones, avoid loading sliders and builder assets everywhere, a CDN, object cache (Redis) on dynamic sites, clean up autoloaded options.

## 4. Security

Keep core, plugins and themes updated (remove unused ones), strong unique passwords and 2FA for admins, least-privilege user roles, plugins only from reputable sources (no nulled/pirated themes or plugins, which commonly contain malware), limit login attempts, HTTPS, `DISALLOW_FILE_EDIT` in `wp-config.php`, regular off-site backups tested by restoring. If hacked: restore from a clean backup, update everything, change all passwords and salts, scan, and check for unknown admin users.

## 5. Troubleshooting

- **"There has been a critical error" / white screen**: enable logging (`WP_DEBUG` true, `WP_DEBUG_LOG` true, `WP_DEBUG_DISPLAY` false in `wp-config.php`) and read `wp-content/debug.log` (it can be web-readable: set `WP_DEBUG_LOG` to a path outside the web root, or delete the log and turn the constants off when done); use the recovery-mode email link; deactivate plugins by renaming `wp-content/plugins/<plugin>` via SFTP or `wp --skip-plugins --skip-themes plugin deactivate <slug>` (plain WP-CLI also crashes on a broken site); switch to a default theme.
- **Plugin conflict**: deactivate all, reactivate one by one (Health Check & Troubleshooting plugin does this for your session only).
- **404s on posts after migration**: Settings → Permalinks → Save (regenerates rewrite rules); check `.htaccess` on Apache.
- **Migration**: a migration plugin or WP-CLI: `wp db export`, copy files, `wp db import`, then `wp search-replace 'https://old.com' 'https://new.com' --skip-columns=guid --dry-run`, then again without `--dry-run` (handles serialized data; plain SQL find/replace breaks it).
- **Memory errors**: raise `WP_MEMORY_LIMIT` and ask the host about PHP limits.

## 6. WP-CLI

`wp plugin list`, `wp plugin update --all`, `wp core update`, `wp user create`, `wp cache flush`, `wp cron event list`. Back up before bulk operations.

## Output

Step-by-step instructions matched to the user's theme type and hosting, code as a child-theme or plugin snippet with security checks, and how to test and roll back.
