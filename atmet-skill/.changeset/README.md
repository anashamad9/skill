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
2. GitHub Action automatically:
   - runs `changeset version`
   - commits version/changelog updates
   - publishes to npm
