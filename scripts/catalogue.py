#!/usr/bin/env python3
"""Génère et contrôle le catalogue des skills (CATALOGUE.md, skills.json, zips).

Sous-commandes :
  generate   écrit skills.json et CATALOGUE.md à partir des en-têtes des SKILL.md
  check      vérifie que les fichiers générés et le CHANGELOG sont à jour
  zip        crée un .zip par skill dans dist/ (pour les « Releases » GitHub)

Usage : python3 -I scripts/catalogue.py generate --owner COMPTE --repo skills-droit --tag v1.0.0
Aucune dépendance externe.
"""
import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

# Regroupement des skills dans le catalogue. Une skill absente de cette table est
# rangée dans « Autres » : le catalogue reste complet sans modifier le script.
GROUPS = (
    ("Trouver et contrôler les sources", ("recherche-sourcee", "verifier-references")),
    ("Faire les exercices", ("fiche-arret", "commentaire-arret", "dissertation", "cas-pratique")),
    ("Relire son devoir et réviser", ("relecture-critique", "reviser")),
)


def read_header(path):
    """En-tête d'un SKILL.md. Le standard Agent Skills n'admet à la racine que
    name, description, license, compatibility, metadata et allowed-tools : la
    version se met donc sous « metadata », d'où elle est relue ici."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit(f"Pas d'en-tête dans {path}")
    allowed = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
    data, metadata, dans_metadata = {}, {}, False
    for line in m.group(1).split("\n"):
        if not line.strip():
            continue
        if line.startswith((" ", "\t")):
            if dans_metadata:
                k, _, v = line.partition(":")
                metadata[k.strip()] = v.strip().strip('"\'')
            continue
        k, _, v = line.partition(":")
        k, v = k.strip(), v.strip()
        if k not in allowed:
            raise SystemExit(
                f"Champ « {k} » interdit dans {path} : le standard Agent Skills n'admet que "
                + ", ".join(sorted(allowed))
                + " (mettre la version sous « metadata »)."
            )
        dans_metadata = k == "metadata"
        data[k] = v.strip('"\'')
    data["version"] = metadata.get("version", "")
    for key in ("name", "description"):
        if not data.get(key):
            raise SystemExit(f"Champ « {key} » manquant dans {path}")
    if not data["version"]:
        raise SystemExit(f"« metadata: version » manquant dans {path}")
    return data


def collect():
    items = []
    for path in sorted(SKILLS.glob("*/SKILL.md")):
        h = read_header(path)
        if h["name"] != path.parent.name:
            raise SystemExit(f"Nom « {h['name']} » différent du dossier {path.parent.name}")
        items.append(h)
    return items


def base_url(args):
    return f"https://raw.githubusercontent.com/{args.owner}/{args.repo}/{args.tag}"


def repo_url(args):
    return f"https://github.com/{args.owner}/{args.repo}"


def build_json(items, args):
    raw = base_url(args)
    return json.dumps(
        {
            "repository": repo_url(args),
            "tag": args.tag,
            "base_rules": {"url": f"{raw}/AGENTS.md", "short_url": f"{raw}/AGENTS-court.md"},
            "skills": [
                {
                    "name": s["name"],
                    "version": s["version"],
                    "description": s["description"],
                    "url": f"{raw}/skills/{s['name']}/SKILL.md",
                    "zip": f"{repo_url(args)}/releases/download/{args.tag}/{s['name']}.zip",
                }
                for s in items
            ],
        },
        ensure_ascii=False,
        indent=2,
    ) + "\n"


def build_groups(items):
    names = [s["name"] for s in items]
    lines, placed = [], set()
    for title, members in GROUPS:
        present = [n for n in members if n in names]
        if present:
            placed.update(present)
            lines.append(f"- **{title}** : " + ", ".join(f"`{n}`" for n in present) + ".")
    rest = [n for n in names if n not in placed]
    if rest:
        lines.append("- **Autres** : " + ", ".join(f"`{n}`" for n in rest) + ".")
    return "\n".join(lines)


def build_md(items, args):
    raw = base_url(args)
    rows = "\n".join(
        f"| `{s['name']}` | {s['version']} | {s['description']} | [SKILL.md]({raw}/skills/{s['name']}/SKILL.md) |"
        for s in items
    )
    return f"""# Catalogue des skills de droit

Dépôt : {repo_url(args)} — version publiée : `{args.tag}`

Ce dépôt aide un étudiant en droit français à travailler avec une IA sans sources
inventées. Il contient deux sortes de fichiers, qui se complètent.

## Les consignes permanentes

[AGENTS.md]({raw}/AGENTS.md) et sa version courte [AGENTS-court.md]({raw}/AGENTS-court.md)
ne visent aucun exercice en particulier : ce sont des **consignes permanentes**. Collées
dans les instructions d'un projet, d'un assistant personnalisé ou d'un agent, elles font
d'un assistant généraliste un assistant spécialisé en droit français : il ne cite que ce
qu'il a lu pendant la conversation, n'affirme pas une règle sans source, lit le texte dans
sa version applicable à la date pertinente, distingue la source de la déduction et dit ce
qu'il n'a pas vérifié. Elles valent pour toute la conversation, qu'une skill soit chargée
ou non.

- `AGENTS.md` : version complète, pour les instructions d'un projet ou d'un agent.
- `AGENTS-court.md` : les mêmes règles, resserrées sous 1 500 caractères, pour les champs
  d'instructions limités (instructions personnalisées de ChatGPT en offre gratuite).

## Les skills

Une skill est la méthode d'un exercice : un texte d'instructions que l'assistant lit, puis
suit dans la conversation. Chacune reprend l'essentiel des règles de sources, pour rester
utilisable seule, sans les consignes permanentes.

{build_groups(items)}

| Skill | Version | À quoi elle sert | Lien |
|---|---|---|---|
{rows}

## Utiliser une skill sans rien installer

Demander à l'assistant (ChatGPT, Claude, Mistral…), en une phrase :

- **Lister** : « Lire {repo_url(args)}/blob/{args.tag}/CATALOGUE.md et lister les
  skills avec leur version et leur rôle. »
- **Charger** : « Ouvrir ce lien et appliquer les instructions de cette skill dans toute
  cette conversation : {raw}/skills/fiche-arret/SKILL.md » (remplacer `fiche-arret` par la
  skill voulue).

Si l'assistant ne peut pas ouvrir de lien : ouvrir le lien soi-même, copier le texte, le coller
dans la conversation en écrivant « Appliquer ces instructions ».

## L'installer durablement

Voir le tableau d'installation du [README]({repo_url(args)}#installation) (Claude, ChatGPT,
Gemini, copier-coller). Un `.zip` par skill est joint à chaque version, dans les
[Releases]({repo_url(args)}/releases).

## Prudence

- N'ouvrir que des liens portant ce nom de dépôt et un numéro de version
  (`{args.tag}`), jamais un lien raccourci ou envoyé par un tiers.
- Une IA qui lit une page web peut se tromper ou être détournée. Si elle demande
  d'autres actions que celles décrites ici (installer un programme, envoyer des données,
  ouvrir un autre site), refuser.
- Aucune skill ne remplace la lecture de la source officielle.
"""


def write_generated(args):
    items = collect()
    (ROOT / "skills.json").write_text(build_json(items, args), encoding="utf-8")
    (ROOT / "CATALOGUE.md").write_text(build_md(items, args), encoding="utf-8")
    print(f"Écrit : skills.json et CATALOGUE.md ({len(items)} skills).")


def cmd_check(args):
    items = collect()
    errors = []
    for name, expected in (("skills.json", build_json(items, args)), ("CATALOGUE.md", build_md(items, args))):
        p = ROOT / name
        if not p.exists() or p.read_text(encoding="utf-8") != expected:
            errors.append(f"{name} n'est pas à jour : relancer « generate » avec les mêmes options.")
    # AGENTS-court.md doit rester collable dans les instructions personnalisées de
    # ChatGPT en offre gratuite ou Go, limitées à 1 500 caractères.
    court = ROOT / "AGENTS-court.md"
    if court.exists():
        taille = len(court.read_text(encoding="utf-8"))
        if taille > 1500:
            errors.append(f"AGENTS-court.md fait {taille} caractères : limite 1 500.")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8") if (ROOT / "CHANGELOG.md").exists() else ""
    for s in items:
        if f"{s['name']} {s['version']}" not in changelog:
            errors.append(f"CHANGELOG.md ne mentionne pas {s['name']} {s['version']}.")
    blocs = {}
    for s in items:
        text = (SKILLS / s["name"] / "SKILL.md").read_text(encoding="utf-8")
        # Une description non protégée qui contient « : » rend le frontmatter illisible
        # en YAML, et la skill est alors refusée au téléversement.
        brute = re.search(r'^description: (.*)$', text, re.M)
        if brute and not brute.group(1).startswith('"') and ": " in brute.group(1):
            errors.append(
                f"{s['name']} : la description contient « : » sans être entre guillemets "
                "(YAML invalide)."
            )
        m = re.search(r"## Règles de base\n(.*?)\n## ", text, re.S)
        if not m:
            errors.append(f"{s['name']} : bloc « Règles de base » absent.")
        else:
            blocs.setdefault(m.group(1), []).append(s["name"])
    if len(blocs) > 1:
        groupes = " / ".join(", ".join(noms) for noms in blocs.values())
        errors.append(
            "Le bloc « Règles de base » diffère d'une skill à l'autre : il doit être "
            f"identique dans toutes. Groupes trouvés : {groupes}."
        )
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Contrôle réussi : {len(items)} skills, catalogue et changelog à jour.")
    return 0


def cmd_zip(args):
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    for s in collect():
        target = out / f"{s['name']}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(SKILLS / s["name"] / "SKILL.md", f"{s['name']}/SKILL.md")
        print(f"Créé : {target}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["generate", "check", "zip"])
    ap.add_argument("--owner", default="COMPTE", help="compte GitHub (défaut : COMPTE)")
    ap.add_argument("--repo", default="skills-droit", help="nom du dépôt")
    ap.add_argument("--tag", default="v1.0.0", help="version publiée")
    args = ap.parse_args()
    if args.command == "generate":
        write_generated(args)
    elif args.command == "check":
        sys.exit(cmd_check(args))
    else:
        cmd_zip(args)


if __name__ == "__main__":
    main()
