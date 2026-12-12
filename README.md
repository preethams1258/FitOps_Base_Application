# FitOps_ML_Validation_Fault_Demo

A small, containerized FitOps fitness metrics application designed to demonstrate a GitHub Actions CI/CD and DevSecOps workflow.

## Features
- BMI calculator
- Maintenance calorie estimate using Mifflin-St Jeor and activity multipliers
- Deterministic Scikit-learn regression validation gate used to demonstrate ML validation in CI

- INTENTIONAL DEMO FAULT: ML validation threshold is set to 0.01 kcal MAE, so the ML validation test should fail and block a PR.

The regression model is trained on synthetic formula-derived data solely to exercise model validation in the pipeline. It is not a clinical model or a substitute for the formula-based calculator.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://localhost:8000

## Run tests
```bash
pytest -q
```
For the intentional failure demonstration, run `pytest -q tests/test_ml_validation.py`; it is expected to fail at the ML validation gate.

## Docker
```bash
docker compose up --build
```

## Git branch strategy
```bash
git checkout -b dev
git push -u origin dev
git checkout -b feature/your-feature
# implement, test, commit, push
```
Open PR from feature branch into `dev`. After review, open PR from `dev` into `main`.
Protect `dev` and `main` with required status checks and at least one review. Configure `main` so only approved PRs can merge.

## GitHub repository configuration
1. Enable Actions and read/write package permission for the workflow as required.
2. Dependabot configuration is included at `.github/dependabot.yml`; enable Dependabot alerts in Settings -> Security.
3. Enable Code Scanning (CodeQL workflow is included).
4. Protect `dev` and `main`; require PRs and the CI checks.
5. Set the CD workflow's deployment environment/approval policy if desired.

## Deployment secrets
Add these repository Actions secrets:
- `DEPLOY_HOST`: public IP or hostname of your Ubuntu server
- `DEPLOY_USER`: SSH user
- `DEPLOY_SSH_KEY`: private SSH key for that user
- `GHCR_READ_TOKEN`: GitHub token with read:packages scope for the server

The GitHub Actions runner also uses `GITHUB_TOKEN` to publish the image. Install Docker on the Ubuntu server and ensure inbound SSH is allowed. The server must permit HTTP on port 80 for this starter setup. For production, put a TLS reverse proxy such as Caddy or Nginx in front of the app and use HTTPS.

## Important deployment gate
The CD workflow listens for completion of the `FitOps CI` workflow on `main` and deploys only when its conclusion is `success`. Configure branch protection so changes reach `main` only through approved PRs with required CI checks. GitHub branch protection is what enforces human approval; the CI workflow itself does not merge PRs.

## Security controls
Gitleaks, Bandit, Trivy filesystem scan, CodeQL, and Dependabot. Review scan findings and tune thresholds deliberately; do not blindly suppress findings.

## API
- `GET /api/health`
- `POST /api/bmi`
- `POST /api/calories`
- `GET /api/ml/validation`



## Repository separation
This ZIP is the FitOps application only. It intentionally contains no GitHub Actions
workflows, CI/CD pipeline, deployment automation, or monitoring dashboard.
Use the separate **FitOps DevOps Control Center** project to validate and deploy
this repository. The Control Center connects to this repository externally.
