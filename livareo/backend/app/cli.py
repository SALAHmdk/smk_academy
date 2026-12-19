"""Administration : création de comptes livreurs (aucune inscription publique).

Usage : python -m app.cli create-user livreur@example.com "Nom affiché"
Le mot de passe est demandé de façon masquée.
"""
import getpass
import sys

from sqlalchemy import select

from .db import get_db, init_db
from .models import User
from .security import hash_password


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[0] not in ("create-user", "disable-user"):
        print(__doc__)
        return 2
    init_db()
    db = next(get_db())
    email = argv[1].strip().lower()
    user = db.scalar(select(User).where(User.email == email))
    if argv[0] == "disable-user":
        if user is None:
            print("Compte introuvable"); return 1
        user.active = False; db.commit(); print("Compte désactivé"); return 0
    password = getpass.getpass("Mot de passe (12 caractères minimum) : ")
    if len(password) < 12:
        print("Mot de passe trop court"); return 1
    if user is None:
        user = User(email=email, password_hash=hash_password(password), display_name=argv[2] if len(argv) > 2 else "")
        db.add(user)
    else:
        user.password_hash = hash_password(password); user.active = True
    db.commit()
    print(f"Compte prêt : {email}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
