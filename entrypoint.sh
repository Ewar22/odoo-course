#!/bin/bash
set -e

# Espera a que PostgreSQL esté disponible
echo "Esperando a que PostgreSQL esté disponible..."
until pg_isready -h db -p 5432 -U odoo; do
    sleep 2
done

echo "PostgreSQL está listo. Iniciando servicios..."

# Elimina archivos .pyc para evitar conflictos de caché
find /mnt/extra-addons -name "*.pyc" -delete

# Inicia el servicio SSH
service ssh start

# Ejecuta Odoo en modo desarrollo y actualiza tu módulo personalizado
exec odoo -d odoo \
          -u grades_manager \
          --dev=all \
          --db_host=db \
          --db_user=odoo \
          --db_password=odoo \
          --log-level=info
