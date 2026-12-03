# Releasing

For maintainers. Both packages are called `namu-ai` and are published from GitHub Actions (`.github/workflows/release.yml`) with trusted publishing, so no token is stored anywhere.

## Each release

1. Bump the version: `python/src/namu/_version.py` for Python; `typescript/package.json` and `typescript/src/version.ts` for JavaScript.
2. Add an entry to `python/CHANGELOG.md` or `typescript/CHANGELOG.md`.
3. Tag and push: `git tag python-vX.Y.Z` or `git tag js-vX.Y.Z`, then `git push --tags`.

The workflow runs the tests, checks that the tag matches the version, and publishes.

## Before tagging

```bash
cd python && python -m build && twine check dist/*
cd typescript && npm pack --dry-run
NAMU_LIVE=1 pytest -m live          # from python/: free endpoints only
npm run test:live                    # from typescript/
```

## Trusted publishers

- PyPI: project `namu-ai`, owner `namu-ai-lab`, repository `namu-sdks`, workflow `release.yml`, environment `pypi`.
- npm: package `namu-ai`, the same repository and workflow, environment `npm`.

Never publish by hand without the owner.
