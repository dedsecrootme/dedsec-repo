# ==========================
# person - Package DED_SEC
# Recherche de personnes
# ==========================


def run(query: str = "") -> str:
    """Point d'entrée du package person."""
    if not query:
        return "[person] Usage : person <pseudo ou nom>"

    output = []
    output.append("╔═ PERSON PACKAGE ═╗")
    output.append(f"Recherche : {query}")
    output.append("Sources   : github, linkedin, twitter, duckduckgo")
    output.append(f"Statut    : requête lancée pour '{query}'")
    return "\n".join(output)
