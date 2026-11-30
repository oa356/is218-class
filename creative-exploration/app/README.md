# Campus resource finder

Run from this folder in WSL, Linux or macOS using Python 3.12+. The local SQLite database persists in this folder. Keep the same private key when restarting. The five campus services and locations are fictional.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
# One-time setup
python -c 'from pathlib import Path; import secrets; p=Path(".django-key"); f=p.open("x"); p.chmod(0o600); f.write(secrets.token_urlsafe(48)); f.close()'
# Each new terminal
export DJANGO_SECRET_KEY="$(cat .django-key)"
python manage.py migrate
python manage.py test
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). The research site links to this local app setup.

1. Create a throwaway account and sign in. Use sample credentials and the fictional service names.
2. Search for `trasnit`. Under **Possible matches**, bookmark **Transit Desk** and look for the save confirmation.
3. Sign out and sign in again. Find **Transit Desk** under **Your bookmarks (1)**. A different account starts with an empty list.
4. Open **Categories** to find Transit Desk under **Transportation**. The same bookmark remains in your dashboard.
5. Use **Display name** or **Password** in the navigation to update the account. Use the new password the next time you sign in.

[Integrated Build and results](../README.md#integrated-build) · [Search strategies](finder/search.py) · [Automated checks](finder/tests.py)
