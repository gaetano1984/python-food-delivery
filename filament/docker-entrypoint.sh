#!/bin/sh
# Avvio del container filament: prepara Laravel al primo avvio, poi lancia il server.
# Ogni passo viene eseguito solo se serve, quindi i riavvii successivi sono veloci.
set -e

[ -f .env ] || cp .env.example .env
[ -f vendor/autoload.php ] || composer install --no-interaction --prefer-dist
grep -q '^APP_KEY=.' .env || php artisan key:generate --force
php artisan migrate --force

exec php artisan serve --host=0.0.0.0 --port=8001
