# ==========================
# osint - Package DED_SEC
# Suite d'outils OSINT
# ==========================

import socket
from datetime import datetime


def run(target: str = "") -> str:
    """Point d'entrée du package osint."""
    if not target:
        return "[osint] Usage : osint <domaine ou IP>"

    output = []
    output.append("╔═ OSINT PACKAGE ═╗")
    output.append(f"Cible : {target}")

    try:
        ip = socket.gethostbyname(target)
        output.append(f"IP    : {ip}")
    except Exception as e:
        output.append(f"IP    : erreur ({e})")

    output.append(f"Date  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    return "\n".join(output)
