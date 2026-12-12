# Faculty demonstration

1. Push this project to a GitHub repository.
2. Create `dev` and `feature/*` branches.
3. Push a feature commit and open a PR into `dev`.
4. Show GitHub Actions running code tests, ML validation, security scans and Docker build.
5. Merge only after required checks and review pass.
6. Open PR from `dev` to `main`; after approval and checks, merge.
7. The CD workflow runs automatically on `main` and deploys to the configured Ubuntu host.

For the failure demo, use this intentionally faulty package, push it to a disposable branch/repository, and show `ML model validation` failing. Do not merge this package to `main`.
