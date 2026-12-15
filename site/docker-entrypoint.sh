#!/bin/sh
set -e
cat > /usr/share/nginx/html/config.json <<EOF
{
    "API_BASE_URL": "${API_BASE_URL:-}"
}
EOF