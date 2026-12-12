---
name: php-development
description: Write, modernize and debug PHP code outside or alongside frameworks, covering modern PHP 8.x features (typed properties, enums, readonly, match, named arguments, attributes), Composer and autoloading (PSR-4), coding standards (PSR-12/PER), PDO with prepared statements, input validation and output escaping, password hashing, sessions and CSRF, error handling and logging, dependency injection basics, testing with PHPUnit or Pest, static analysis (PHPStan, Psalm), performance (OPcache, profiling), upgrading legacy PHP 5/7 code, and deployment with PHP-FPM. Use when someone is writing plain PHP, maintaining a legacy PHP app, fixing a PHP error or security issue, or upgrading PHP versions.
---

# PHP Development

## 1. Context

PHP version (`php -v`; 8.1 and older are end-of-life, 8.2 reaches end-of-life on 31 Dec 2026: target 8.4/8.5), framework if any (Laravel, Symfony, WordPress have their own conventions), Composer usage, database, web server (Nginx + PHP-FPM, Apache), and the full error message with file and line (enable `display_errors` only in development; log errors in production).

## 2. Modern PHP

```php
<?php
declare(strict_types=1);

namespace App\Orders;

enum OrderStatus: string
{
    case Pending = 'pending';
    case Paid = 'paid';
    case Refunded = 'refunded';
}

final class Order
{
    public function __construct(
        public readonly int $id,
        public readonly int $totalCents,
        public readonly OrderStatus $status = OrderStatus::Pending,
    ) {}

    public function label(): string
    {
        return match ($this->status) {
            OrderStatus::Pending => 'Awaiting payment',
            OrderStatus::Paid => 'Paid',
            OrderStatus::Refunded => 'Refunded',
        };
    }
}
```
`declare(strict_types=1)`, type declarations everywhere, constructor promotion, enums instead of string constants, `match` instead of switch, null-safe `?->`, first-class callables, `readonly` properties/classes; avoid dynamic properties (deprecated in 8.2).

## 3. Composer and structure

`composer init`, PSR-4 autoloading (`"autoload": {"psr-4": {"App\\": "src/"}}`, then `composer dump-autoload`), `vendor/` not committed, `composer.lock` committed for applications, `composer audit` for known vulnerabilities. Public web root contains only `index.php` and assets; everything else outside it.

## 4. Database (PDO)

```php
// MySQL DSN example: 'mysql:host=localhost;dbname=app;charset=utf8mb4'
$pdo = new PDO($dsn, $user, $pass, [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    PDO::ATTR_EMULATE_PREPARES => false,
]);
$stmt = $pdo->prepare('SELECT id, email FROM users WHERE email = :email');
$stmt->execute(['email' => $email]);
$user = $stmt->fetch();
```
**Always** prepared statements with bound parameters (never concatenate input into SQL); the old `mysql_*` functions were removed in PHP 7. Transactions with `beginTransaction`/`commit`/`rollBack`.

## 5. Security essentials

- Validate input (`filter_var`, explicit checks) and escape output for its context: `htmlspecialchars($s, ENT_QUOTES, 'UTF-8')` in HTML, JSON with `json_encode`, URLs with `rawurlencode`.
- Passwords: `password_hash($pw, PASSWORD_DEFAULT)` and `password_verify`; never MD5/SHA1.
- Sessions: `session.use_strict_mode=1`, `session_regenerate_id(true)` on login, cookies `Secure`, `HttpOnly`, `SameSite=Lax`; CSRF tokens on state-changing forms (`bin2hex(random_bytes(32))`, compared with `hash_equals`).
- File uploads: check size and MIME type from content, generate new filenames, store outside the web root, never execute uploads.
- Never `eval`, `unserialize` untrusted data (use JSON), or include files based on user input.
- Secrets in environment variables/config outside the web root.

## 6. Errors and logging

Exceptions with typed catch blocks, a top-level handler returning a generic error page and logging details (Monolog), error reporting `E_ALL` in development, no stack traces to users in production.

## 7. Quality

PHPUnit or Pest tests, PHPStan/Psalm at a gradually increasing level, PHP-CS-Fixer or PHP_CodeSniffer for style (PER Coding Style), Rector for automated upgrades and refactors.

## 8. Legacy upgrades

Upgrade one minor version at a time (7.4 → 8.0 → 8.1 …) with tests; use Rector rulesets and PHPCompatibility checks; common breaks: removed `each()`/`create_function`, stricter string-to-number comparisons in 8.0, `null` passed to non-nullable internal parameters (deprecated in 8.1), dynamic properties (8.2), implicitly nullable parameter types (`Type $x = null`) deprecated in 8.4 (use `?Type`), and the default bcrypt cost raised to 12 in 8.4.

## 9. Performance and deployment

OPcache enabled in production (with appropriate memory and validation settings), Composer `--no-dev --optimize-autoloader` for deploys, PHP-FPM pool sizing to memory, profiling with Xdebug/Blackfire/SPX, caching (APCu, Redis), and HTTP caching headers.

## Output

Modern, typed PHP code with namespaces and Composer autoloading, secure database and output handling, tests, static-analysis notes, and version-specific upgrade steps where relevant.
