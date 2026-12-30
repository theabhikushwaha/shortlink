# Shortlink
A small self-hosted link shortener built with Django.

## Run locally (Python 3.10+)
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

From the repository root, run this once to create your Git-ignored local key file.

```sh
python -c "from django.core.management.utils import get_random_secret_key; from pathlib import Path; Path('shortlink/.django-secret-key').open('x', encoding='utf-8').write(get_random_secret_key())"
```

Keep this file between terminal sessions. Django uses `DJANGO_SECRET_KEY` when
provided and reads the local file in debug mode when the variable is unset.

```sh
python shortlink/manage.py migrate
python shortlink/manage.py test
python shortlink/manage.py runserver
```

Open http://127.0.0.1:8000 and create an account.

## Deploy
To put it online, follow [DEPLOY.md](DEPLOY.md). The default settings are for
local use only, so don't expose `runserver` to the internet.

## License
MIT, see [LICENSE](LICENSE).

## Before putting it online
The defaults are for local use only. Set `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY`,
`DJANGO_ALLOWED_HOSTS` and `DJANGO_CSRF_ORIGINS`, and serve with Gunicorn or similar
behind HTTPS. Signup is open and there is no rate limiting, so add both controls first.
HTTPS cookie settings and HSTS also need configuring (`manage.py check --deploy`).
