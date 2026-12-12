# Faculty demonstration

1. Push this project to a GitHub repository.
2. Create `dev` and `feature/*` branches.
3. Push a feature commit and open a PR into `dev`.
4. Show GitHub Actions running code tests, ML validation, security scans and Docker build.
5. Merge only after required checks and review pass.
6. Open PR from `dev` to `main`; after approval and checks, merge.
7. The CD workflow runs automatically on `main` and deploys to the configured Ubuntu host.

This package is the passing baseline/feature application.
