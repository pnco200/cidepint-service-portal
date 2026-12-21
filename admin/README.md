# Flask API and staff dashboard

[CIDEPINT Service Portal](../README.md) · [Vue setup](../portal/README.md)

Use Python 3.12, Poetry 1.8 and a running PostgreSQL server. Run the following commands from `admin/` in Bash.

```bash
poetry install --no-root
cp .env.example .env
```

Set `DB_USER` and `DB_PASS` in `.env`. Generate separate values for `SECRET_KEY`, `JWT_SECRET_KEY` and `DEMO_PASSWORD` with `poetry run python -c "import os; print(os.urandom(32).hex())"`. Quote values containing shell characters.

Load the settings in each new shell.

```bash
set -a
source .env
set +a
```

## Demo database

Create an empty database once. The seed data references IDs starting at 1, so use a fresh database for each demo.

```bash
createdb -h "$DB_HOST" -p "$DB_PORT" -U "$DB_USER" "$DB_NAME"
poetry run flask --app app initdb
poetry run flask --app app seeddb
```

## Run and test

```bash
poetry run python -m pytest -q
poetry run flask --app app run --host 127.0.0.1 --port 5000
```

Open [staff sign-in](http://127.0.0.1:5000/auth/) as `jane@example.org` with `DEMO_PASSWORD`. The [sample search](http://127.0.0.1:5000/api/services/search?q=Algebra&type=ANALISIS) returns one match from Instituto de Matematica.

For Google sign-in, set `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`. Email confirmation uses Gmail SMTP with `MAIL_USERNAME` and `MAIL_PASSWORD`. Seeded accounts work without either integration.
