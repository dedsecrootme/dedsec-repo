# ==========================
# crypto - Package DED_SEC
# Hachage et cryptographie
# ==========================

import hashlib
import base64


def run(text: str = "") -> str:
    """Point d'entrée du package crypto."""
    if not text:
        return "[crypto] Usage : crypto <texte à hacher>"

    output = []
    output.append("╔═ CRYPTO PACKAGE ═╗")
    output.append(f"Texte    : {text}")
    output.append(f"MD5      : {hashlib.md5(text.encode()).hexdigest()}")
    output.append(f"SHA1     : {hashlib.sha1(text.encode()).hexdigest()}")
    output.append(f"SHA256   : {hashlib.sha256(text.encode()).hexdigest()}")
    b64 = base64.b64encode(text.encode()).decode()
    output.append(f"Base64   : {b64}")
    return "\n".join(output)
