#!/bin/sh
set -eu

MYSQL_DATADIR="${MYSQL_DATADIR:-/var/lib/mysql}"
DB_PORT="${DB_PORT:-3306}"
DB_USER="${DB_USER:-app_user}"
DB_PASSWORD="${DB_PASSWORD:-0269}"
DB_NAME="${DB_NAME:-dk_db}"

mkdir -p /run/mysqld "$MYSQL_DATADIR"
chown -R mysql:mysql /run/mysqld "$MYSQL_DATADIR"

if [ ! -d "$MYSQL_DATADIR/mysql" ]; then
    mariadb-install-db --user=mysql --datadir="$MYSQL_DATADIR" --skip-test-db
fi

mysqld_safe --datadir="$MYSQL_DATADIR" --bind-address=0.0.0.0 --port="$DB_PORT" &
MYSQL_PID="$!"

for _ in $(seq 1 60); do
    if mysqladmin ping --protocol=tcp -h127.0.0.1 -P"$DB_PORT" --silent; then
        break
    fi
    sleep 1
done

mysql --protocol=socket -uroot <<SQL
CREATE DATABASE IF NOT EXISTS \`${DB_NAME}\` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS '${DB_USER}'@'%' IDENTIFIED BY '${DB_PASSWORD}';
ALTER USER '${DB_USER}'@'%' IDENTIFIED BY '${DB_PASSWORD}';
GRANT ALL PRIVILEGES ON \`${DB_NAME}\`.* TO '${DB_USER}'@'%';
FLUSH PRIVILEGES;
SQL

trap 'kill "$MYSQL_PID" 2>/dev/null || true' INT TERM
wait "$MYSQL_PID"
