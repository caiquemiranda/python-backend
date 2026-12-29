#!/usr/bin/env bash
# Inicia um projeto e confirma que ele responde.
# Uso: iniciar.sh <pasta> <arquivo de entrada> <endereço>
set -euo pipefail
cd "$1"

if [ "$2" = manage.py ]; then
  python manage.py makemigrations --check --dry-run
  python manage.py migrate --verbosity 0
  python manage.py runserver --noreload 8000 > /tmp/servidor.log 2>&1 &
else
  python "$2" > /tmp/servidor.log 2>&1 &
fi

for _ in $(seq 30); do
  codigo=$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:$3" || true)
  if [ "$codigo" = 200 ]; then echo "$1 respondeu em $3"; exit 0; fi
  sleep 1
done

echo "$1 não respondeu em $3 (último código: $codigo)"
cat /tmp/servidor.log
exit 1
