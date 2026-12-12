set -eu
cid=$(docker run --rm -d --network none -e POSTGRES_PASSWORD="$(python -c 'import secrets;print(secrets.token_hex(24))')" postgres:16-alpine)
trap 'docker stop "$cid" >/dev/null' EXIT
for i in $(seq 1 45); do
  if docker exec "$cid" pg_isready -h 127.0.0.1 -U postgres >/dev/null; then break; fi
  sleep 1
done
docker cp data/rules.csv "$cid:/tmp/rules.csv"
docker exec -i "$cid" psql -U postgres -v ON_ERROR_STOP=1 <<'SQL'
CREATE TABLE docs(id text PRIMARY KEY,tenant text,role text,active int,body text);
\copy docs FROM '/tmp/rules.csv' CSV HEADER
SELECT tenant, count(*) FROM docs WHERE active=1 GROUP BY tenant ORDER BY tenant;
CREATE INDEX docs_scope ON docs(tenant,active);
ANALYZE docs;
EXPLAIN ANALYZE SELECT id FROM docs WHERE tenant='A' AND active=1;
BEGIN;
UPDATE docs SET active=0 WHERE id='A01';
SELECT count(*) FROM docs WHERE tenant='A' AND active=1;
ROLLBACK;
SELECT count(*) FROM docs WHERE tenant='A' AND active=1;
SQL
