<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/namu-github-fr-kola.png">
  <img alt="Namu. L’IA qui parle nos langues." src=".github/assets/namu-github-fr.png">
</picture>

# SDK Namu

Français · [English](README.en.md)

Les bibliothèques officielles de l’API Namu, pour Python et JavaScript : reconnaissance vocale, synthèse vocale, traduction et agent vocal, en hausa, zarma, peul, kanouri, tamasheq et français.

| | Paquet | Installer | Importer |
| --- | --- | --- | --- |
| Python 3.9+ | [`namu-ai` sur PyPI](https://pypi.org/project/namu-ai/) | `pip install namu-ai` | `from namu import Namu` |
| JavaScript et TypeScript, Node 18+ | [`namu-ai` sur npm](https://www.npmjs.com/package/namu-ai) | `npm install namu-ai` | `import { Namu } from "namu-ai"` |

## Premier appel

Créez une clé sur [platform.namuai-lab.com](https://platform.namuai-lab.com/fr/account/keys), puis gardez-la sur votre serveur, dans la variable `NAMU_API_KEY`.

```python
from namu import Namu

client = Namu()  # lit NAMU_API_KEY

audio = client.speech("Sannu da zuwa! Muna farin cikin jin muryarku.", language="ha", voice="female-1")
open("bienvenue.wav", "wb").write(audio)
```

```javascript
import { writeFile } from "node:fs/promises";
import { Namu } from "namu-ai";

const namu = new Namu(); // lit NAMU_API_KEY

const audio = await namu.speech("Sannu da zuwa! Muna farin cikin jin muryarku.", { language: "ha", voice: "female-1" });
await writeFile("bienvenue.wav", Buffer.from(audio));
```

Une voix se choisit par sa langue et son numéro : `female-1` en hausa et `female-1` en zarma sont deux voix différentes. `voices()` donne la liste, langue par langue. Sans `voice`, c’est la voix par défaut de la langue qui parle.

## Ce que font les bibliothèques

| Méthode | Rôle |
| --- | --- |
| `speech` | Transforme un texte en parole |
| `transcribe` | Transforme une parole en texte |
| `translate` | Traduit un texte ou une parole, avec le français |
| `converse` | Un tour de conversation avec l’agent vocal |
| `voices`, `models`, `usage` | Les voix, les modèles et votre consommation du mois |

Les deux bibliothèques ont les mêmes méthodes, des réponses typées, une erreur par code d’état, et réessaient seules après une coupure réseau.

## Documentation

- [Python](https://developers.namuai-lab.com/fr/sdks/python) et [JavaScript](https://developers.namuai-lab.com/fr/sdks/javascript)
- [Toute la documentation de l’API](https://developers.namuai-lab.com/fr)
- Ce qui change à chaque version : [Python](python/CHANGELOG.md), [JavaScript](typescript/CHANGELOG.md)

## Contribuer

Un bug, une erreur dans un exemple ? Ouvrez une [issue](https://github.com/namu-ai-lab/namu-sdks/issues). Pour proposer un changement, lisez [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

[Apache 2.0](LICENSE)
