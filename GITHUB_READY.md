# GitHub publication handoff

This repository is locally committed on branch `main` at release `0.2.0`.

The current Vicena Science Computer session did not expose an authenticated GitHub CLI or an existing remote URL, so no push was attempted and no repository ownership is implied.

When an authorized public repository URL is available:

```bash
git remote add origin <authorized-public-repository-url>
git push -u origin main
```

After publication, replace the placeholder URL in `CITATION.cff` with the final public repository URL and commit that metadata change. Keep the creator attribution, non-endorsement language, and safety boundary intact.
