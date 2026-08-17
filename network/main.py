# ==========================
# network - Package DED_SEC
# Analyse réseau
# ==========================

import socket


COMMON_PORTS = [21, 22, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 8080]


def run(target: str = "") -> str:
    """Point d'entrée du package network."""
    if not target:
        return "[network] Usage : network <domaine ou IP>"

    output = []
    output.append("╔═ NETWORK PACKAGE ═╗")
    output.append(f"Cible : {target}")

    try:
        ip = socket.gethostbyname(target)
        output.append(f"IP    : {ip}")
    except Exception as e:
        output.append(f"IP    : erreur ({e})")
        return "\n".join(output)

    open_ports = []
    for port in COMMON_PORTS:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((ip, port))
        if result == 0:
            open_ports.append(str(port))
        sock.close()

    output.append(f"Ports ouverts : {', '.join(open_ports) if open_ports else 'aucun'}")
    return "\n".join(output)
