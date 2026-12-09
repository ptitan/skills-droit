# Catalogue des skills de droit

Dépôt : https://github.com/ptitan/skills-droit — version publiée : `v1.0.0`

Ce dépôt aide un étudiant en droit français à travailler avec une IA sans sources
inventées. Il contient deux sortes de fichiers, qui se complètent.

## Les consignes permanentes

[AGENTS.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/AGENTS.md) et sa version courte [AGENTS-court.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/AGENTS-court.md)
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

- **Trouver et contrôler les sources** : `recherche-sourcee`, `verifier-references`.
- **Faire les exercices** : `fiche-arret`, `commentaire-arret`, `dissertation`, `cas-pratique`.
- **Relire son devoir et réviser** : `relecture-critique`, `reviser`.

| Skill | Version | À quoi elle sert | Lien |
|---|---|---|---|
| `cas-pratique` | 1.0.0 | Aide un étudiant en droit français à résoudre un cas pratique (faits, qualification, problème de droit, règle, application, conclusion) : guidage pas à pas et correction de sa copie, ou résolution complète s'il le demande. À utiliser pour un cas pratique ou une consultation, pas pour une dissertation. | [SKILL.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/skills/cas-pratique/SKILL.md) |
| `commentaire-arret` | 1.0.0 | Aide un étudiant en droit français à préparer un commentaire d'arrêt (analyse de la décision, problématique, plan en deux parties et deux sous-parties) : guidage étape par étape et critique du plan qu'il propose, ou analyse et plan complets s'il le demande, rédaction incluse sur demande. À utiliser pour un commentaire d'arrêt, pas pour une simple fiche. | [SKILL.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/skills/commentaire-arret/SKILL.md) |
| `dissertation` | 1.0.0 | Aide un étudiant en droit français à préparer une dissertation juridique (analyse du sujet, problématique, plan en deux parties et deux sous-parties) : guidage étape par étape et critique du plan qu'il propose, ou analyse et plan complets s'il le demande, rédaction incluse sur demande. À utiliser pour une dissertation, pas pour un cas pratique ni un commentaire. | [SKILL.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/skills/dissertation/SKILL.md) |
| `fiche-arret` | 1.0.0 | Guide un étudiant en droit français pour établir la fiche d'une décision de justice (faits, procédure, prétentions, problème de droit, solution, portée) et corrige la sienne, ou établit la fiche complète s'il le demande. À utiliser quand l'étudiant donne un arrêt ou une décision à ficher. | [SKILL.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/skills/fiche-arret/SKILL.md) |
| `recherche-sourcee` | 1.0.0 | Aide un étudiant en droit français à trouver un texte, une décision ou une notion, et à la citer avec des sources officielles vérifiables. À utiliser pour toute question qui demande un article, un arrêt, une décision ou l'état du droit sur un point précis. | [SKILL.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/skills/recherche-sourcee/SKILL.md) |
| `relecture-critique` | 1.0.0 | Relit un devoir juridique rédigé par l'étudiant (dissertation, commentaire, cas pratique, fiche), en critique le fond, la méthode et la forme, et propose des corrections, jusqu'à la réécriture s'il la demande. À utiliser avant de rendre un devoir ou pour s'entraîner. | [SKILL.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/skills/relecture-critique/SKILL.md) |
| `reviser` | 1.0.0 | Aide un étudiant en droit français à réviser une notion, un chapitre ou un cours (explication, questions d'entraînement, flashcards, fiche de synthèse, plan de révision). À utiliser pour apprendre et se tester. | [SKILL.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/skills/reviser/SKILL.md) |
| `verifier-references` | 1.0.0 | Vérifie une par une les références juridiques (articles, arrêts, décisions, auteurs) d'un texte, qu'il vienne de l'étudiant ou d'une IA. À utiliser avant de reprendre une réponse d'IA dans un devoir ou pour contrôler une bibliographie. | [SKILL.md](https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/skills/verifier-references/SKILL.md) |

## Utiliser une skill sans rien installer

Demander à l'assistant (ChatGPT, Claude, Mistral…), en une phrase :

- **Lister** : « Lire https://github.com/ptitan/skills-droit/blob/v1.0.0/CATALOGUE.md et lister les
  skills avec leur version et leur rôle. »
- **Charger** : « Ouvrir ce lien et appliquer les instructions de cette skill dans toute
  cette conversation : https://raw.githubusercontent.com/ptitan/skills-droit/v1.0.0/skills/fiche-arret/SKILL.md » (remplacer `fiche-arret` par la
  skill voulue).

Si l'assistant ne peut pas ouvrir de lien : ouvrir le lien soi-même, copier le texte, le coller
dans la conversation en écrivant « Appliquer ces instructions ».

## L'installer durablement

Voir le tableau d'installation du [README](https://github.com/ptitan/skills-droit#installation) (Claude, ChatGPT,
Gemini, copier-coller). Un `.zip` par skill est joint à chaque version, dans les
[Releases](https://github.com/ptitan/skills-droit/releases).

## Prudence

- N'ouvrir que des liens portant ce nom de dépôt et un numéro de version
  (`v1.0.0`), jamais un lien raccourci ou envoyé par un tiers.
- Une IA qui lit une page web peut se tromper ou être détournée. Si elle demande
  d'autres actions que celles décrites ici (installer un programme, envoyer des données,
  ouvrir un autre site), refuser.
- Aucune skill ne remplace la lecture de la source officielle.
