import re

RE_FAB = re.compile(r"\bFAB\s?\d+\s?([RL])", re.IGNORECASE)


def sens_smeg(nom):
    """'droite' / 'gauche' d'après la référence Smeg FABxxR... / FABxxL..., sinon None."""
    m = RE_FAB.search(nom or "")
    if not m:
        return None
    return "droite" if m.group(1).upper() == "R" else "gauche"


def garder(nom, r):
    """Filtre un produit selon la config de la recherche : sens, exclure_regex, inclure_regex."""
    nom = nom or ""
    sens = r.get("sens")
    if sens:
        s = sens_smeg(nom)
        if s is not None and s != sens:
            return False
    for motif in r.get("exclure_regex", []):
        if re.search(motif, nom, re.IGNORECASE):
            return False
    inclure = r.get("inclure_regex", [])
    if inclure and not any(re.search(m, nom, re.IGNORECASE) for m in inclure):
        return False
    return True


def annoter(nom, r):
    """Ajoute le sens d'ouverture au nom quand la recherche en demande un."""
    if r.get("sens"):
        s = sens_smeg(nom)
        return f"{nom} [ouverture {s}]" if s else f"{nom} [sens non vérifié]"
    return nom
