# Skills de droit pour étudiants

Un ensemble de consignes pour travailler le droit français avec une IA, sans qu'elle
invente de sources. Elle fait d'abord travailler l'étudiant — il propose, elle corrige —
et fait le travail elle-même quand il le demande. Ces consignes marchent avec Claude,
ChatGPT et tout assistant capable de suivre
des instructions écrites.

**Principe** : l'IA guide par défaut — elle fait proposer l'étudiant, corrige, donne
l'étape suivante — et livre le travail achevé (explication, plan, fiche, correction,
rédaction) s'il le demande. Dans tous les cas, elle
ne cite que des sources lues pendant la conversation (base JusticeLibre si l'assistant
y a accès, sinon sites officiels), ou fournies par l'étudiant.

## Contenu

| Fichier | Rôle |
|---|---|
| `AGENTS.md` | Consignes de base, version complète : posture, règles de sources, droit à date, confidentialité |
| `AGENTS-court.md` | Version courte (moins de 1 500 caractères) pour les instructions personnalisées de ChatGPT en offre gratuite |
| `skills/recherche-sourcee` | Trouver et citer un texte ou une décision, avec des sources officielles |
| `skills/verifier-references` | Contrôler les références d'un texte (celui de l'étudiant ou celui d'une IA) |
| `skills/fiche-arret` | Faire la fiche d'une décision, parties qualifiées |
| `skills/commentaire-arret` | Préparer un commentaire d'arrêt : analyse, problématique, plan |
| `skills/dissertation` | Préparer une dissertation : analyse du sujet, problématique, plan |
| `skills/cas-pratique` | Résoudre un cas pratique |
| `skills/relecture-critique` | Faire relire et corriger un devoir |
| `skills/reviser` | Réviser : explications, quiz, flashcards, plan de révision |

Chaque skill est un dossier avec un fichier `SKILL.md` : un en-tête (`name`,
`description`), un bloc « Règles de base » qui la rend autonome, puis des instructions en
français.

## Utiliser sans rien installer

Demander à l'assistant : « Lire le fichier `CATALOGUE.md` de ce dépôt et lister les skills,
avec leur version. » Puis : « Charger la skill `fiche-arret` et l'appliquer dans cette
conversation. » Le catalogue ([CATALOGUE.md](CATALOGUE.md), [skills.json](skills.json)) donne les liens et les versions.
Le détail des versions est dans `CHANGELOG.md`.

## Installation

Ces modes d'installation sont ceux que décrivaient les éditeurs le 9 décembre 2026 (vérifier les
pages d'aide, elles changent) :

| Outil | Comment |
|---|---|
| **Claude** (claude.ai, toutes offres, y compris gratuite) | Compresser un dossier de skill en `.zip`, puis *Customize → Skills → Upload a skill*. L'exécution de code doit être activée dans *Settings → Capabilities* (comptes individuels) ; dans une offre Team ou Enterprise, c'est l'administrateur qui règle *Organization settings → Plugins & skills*. [Aide Anthropic](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| **Claude Code** | Copier le dossier dans `~/.claude/skills/` ou dans `.claude/skills/` du projet. [Doc](https://code.claude.com/docs/en/skills) |
| **ChatGPT** | Les skills sont documentées pour les offres Business, Enterprise, Healthcare et Edu, sous réserve des paramètres de l'espace : *Plugins → Skills → Add → Upload*. [Aide OpenAI](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). Pour les autres offres, utiliser la méthode du copier-coller ci-dessous. |
| **Gemini** (compte Google personnel, 18 ans ou plus) | *Customize → Skills*, puis importer le `SKILL.md` (site gemini.google.com ou appli Mac). Les Gems sont remplacés par les skills ; pour les comptes professionnels et universitaires, la transition est annoncée pour 2027. [Aide Google](https://support.google.com/gemini/answer/18560919) |
| **Autre assistant** | Méthode du copier-coller. |

Une skill installée seule n'apporte pas `AGENTS.md` : elle contient ses propres règles de
base ; pour la version complète, coller aussi le contenu de `AGENTS.md` dans les
instructions du projet (Claude, ChatGPT) ou de l'assistant.

### Méthode du copier-coller (marche partout)

1. Créer un projet (ou un assistant personnalisé) dans l'outil choisi.
2. Coller le contenu de `AGENTS.md` dans les instructions du projet.
3. Au début d'une conversation, coller le contenu de la skill voulue (sans l'en-tête), puis
   la demande.

Les instructions personnalisées de ChatGPT sont limitées à 1 500 caractères en offre
gratuite ou Go, et à 5 000 en Plus, Pro, Business, Enterprise et Edu, d'après la
[page d'aide d'OpenAI](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions).
`AGENTS.md` (environ 6 100 caractères) ne tient dans aucun de ces deux champs : le coller
dans les instructions d'un projet, qui n'a pas cette limite, ou en début de conversation.
Dans les instructions personnalisées, utiliser `AGENTS-court.md`, calibré pour les 1 500
caractères de l'offre gratuite.

## Recherche : comment les sources sont choisies

1. JusticeLibre, si l'outil est disponible dans la session (service gratuit qui rassemble
   textes et décisions officiels ; s'il n'apparaît pas dans les outils de l'assistant,
   cette ligne ne s'applique pas).
2. Sinon, uniquement des sites officiels : Légifrance ; conseil-constitutionnel.fr ;
   Judilibre (courdecassation.fr) ; conseil-etat.fr (ArianeWeb) et
   opendata.justice-administrative.fr ; EUR-Lex et curia.europa.eu ; HUDOC.
3. Si l'IA n'a pas accès au web, lui coller le texte à étudier. Elle ne doit jamais citer
   de mémoire.

La doctrine n'est citée que si l'étudiant en fournit le passage ou si l'IA l'a lue en accès
ouvert (HAL, par exemple).

## Avertissements

- Ces skills **ne garantissent pas** l'absence d'erreur. Toute référence se vérifie sur la
  source officielle avant d'être reprise dans un devoir.
- **Aucune donnée personnelle réelle** (client, dossier, personne identifiable) n'y a sa place.
- Vérifier les règles de l'université ou de l'enseignant sur l'usage de l'IA et déclarer
  cet usage quand c'est exigé.
- Ce sont des outils pédagogiques, pas des conseils juridiques.

## Licence

MIT (voir `LICENSE`). Les contributions sont bienvenues.
