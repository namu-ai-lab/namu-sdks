# Contribuer aux SDK Namu

Français · [English](#contributing-to-the-namu-sdks)

Merci de nous aider. Pour une petite correction, ouvrez directement une pull request. Pour un changement plus important, ouvrez d’abord une [issue](https://github.com/namu-ai-lab/namu-sdks/issues).

## Travailler en local

```bash
cd python && pip install -e ".[dev]" && pytest
cd typescript && npm ci && npm test
```

## Règles

- Les deux bibliothèques restent identiques : une méthode, un argument ou une erreur ajoutés à l’une sont ajoutés à l’autre dans la même pull request.
- Chaque correction de bug vient avec un test.
- Aucune dépendance de plus : `requests` seulement en Python, aucune en TypeScript.
- Ne mettez jamais une vraie clé d’API dans le code ou les tests.

Chaque participant suit le [code de conduite](https://github.com/namu-ai-lab/.github/blob/main/CODE_OF_CONDUCT.md).

---

# Contributing to the Namu SDKs

Thank you for helping. For a small fix, open a pull request directly. For anything larger, open an [issue](https://github.com/namu-ai-lab/namu-sdks/issues) first.

## Working locally

```bash
cd python && pip install -e ".[dev]" && pytest
cd typescript && npm ci && npm test
```

## Rules

- The two libraries stay the same: a method, argument or error added to one is added to the other in the same pull request.
- Every bug fix comes with a test.
- No new dependencies: only `requests` in Python, none in TypeScript.
- Never put a real API key in code or tests.

Everyone who takes part follows the [code of conduct](https://github.com/namu-ai-lab/.github/blob/main/CODE_OF_CONDUCT.md#code-of-conduct).
