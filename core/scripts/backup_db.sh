#!/bin/bash
# Simple dump script (requiere pg_dump instalado y variables de env)
PGHOST=${POSTGRES_HOST:-localhost}
PGUSER=${POSTGRES_USER:-admin}
PGDB=${POSTGRES_DB:-autoadflow}
pg_dump -h $PGHOST -U $PGUSER $PGDB > backup-$(date +%F).sql
