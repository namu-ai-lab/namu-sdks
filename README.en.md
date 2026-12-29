<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/namu-github-en-kola.png">
  <img alt="Namu. AI that speaks our languages." src=".github/assets/namu-github-en.png">
</picture>

# Namu SDKs

[Français](README.md) · English

The official libraries for the Namu API, for Python and JavaScript: speech recognition, speech synthesis, translation and a voice agent, in Hausa, Zarma, Fulfulde, Kanuri, Tamasheq and French.

| | Package | Install | Import |
| --- | --- | --- | --- |
| Python 3.9+ | [`namu-ai` on PyPI](https://pypi.org/project/namu-ai/) | `pip install namu-ai` | `from namu import Namu` |
| JavaScript and TypeScript, Node 18+ | [`namu-ai` on npm](https://www.npmjs.com/package/namu-ai) | `npm install namu-ai` | `import { Namu } from "namu-ai"` |

## First call

Create a key on [platform.namuai-lab.com](https://platform.namuai-lab.com/account/keys), then keep it on your server, in the `NAMU_API_KEY` variable.

```python
from namu import Namu

client = Namu()  # reads NAMU_API_KEY

audio = client.speech("Sannu da zuwa! Muna farin cikin jin muryarku.", language="ha", voice="female-1")
open("welcome.wav", "wb").write(audio)
```

```javascript
import { writeFile } from "node:fs/promises";
import { Namu } from "namu-ai";

const namu = new Namu(); // reads NAMU_API_KEY

const audio = await namu.speech("Sannu da zuwa! Muna farin cikin jin muryarku.", { language: "ha", voice: "female-1" });
await writeFile("welcome.wav", Buffer.from(audio));
```

A voice is chosen by its language and its number: `female-1` in Hausa and `female-1` in Zarma are two different voices. `voices()` lists them, language by language. Without `voice`, the language's default voice speaks.

## What the libraries do

| Method | What it does |
| --- | --- |
| `speech` | Turns text into speech |
| `transcribe` | Turns speech into text |
| `translate` | Translates text or speech, with French |
| `converse` | One turn of conversation with the voice agent |
| `voices`, `models`, `usage` | The voices, the models and your use this month |

Both libraries have the same methods, typed responses and one error class per status code, and they retry on their own after a network failure.

## Documentation

- [Python](https://developers.namuai-lab.com/sdks/python) and [JavaScript](https://developers.namuai-lab.com/sdks/javascript)
- [All the API documentation](https://developers.namuai-lab.com)
- What changed in each version: [Python](python/CHANGELOG.md), [JavaScript](typescript/CHANGELOG.md)

## Contributing

A bug, or a mistake in an example? Open an [issue](https://github.com/namu-ai-lab/namu-sdks/issues). To propose a change, read [CONTRIBUTING.md](CONTRIBUTING.md#contributing-to-the-namu-sdks).

## Licence

[Apache 2.0](LICENSE)
