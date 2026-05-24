# Changesets

This project uses Changesets for automated versioning and changelog generation.

## Create a release note

Run:

```bash
npm run changeset
```

Then choose:
- patch for fixes
- minor for backward-compatible features
- major for breaking changes

Commit the generated file under `.changeset/` with your code changes.

## Automated release flow

1. Merge PRs with changesets into `main`.
2. GitHub Action opens/updates a "Version Packages" PR.
3. Merge that PR to:
   - update `package.json` version
   - update `CHANGELOG.md`
   - publish to npm automatically
