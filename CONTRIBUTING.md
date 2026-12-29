# Contributing to Complete OAuth

Thank you for your interest in contributing to **Complete OAuth**! We welcome contributions of all sizes — from documentation fixes and small bugs to security improvements and new features.

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

## How to Pick an Issue

1. Browse the [open issues](https://github.com/pseudorex/Complete_OAuth/issues).
2. Look for labels that match your experience:
   - `good first issue` — beginner-friendly, well-scoped tasks.
   - `bug` — reproducible defects in the existing code.
   - `security` — security vulnerabilities and hardening.
   - `documentation` — README, comments, guides, and API docs.
   - `enhancement` — improvements and new features.
   - `help wanted` — issues where maintainer would especially appreciate help.
3. Comment on the issue you'd like to work on so others know it's taken and we can avoid duplicate work.

## Local Setup

1. Ensure you have **Python 3.10+**, **PostgreSQL**, and **Redis** available locally.
2. Fork the repository on GitHub and clone your fork:

   ```bash
   git clone https://github.com/<your-username>/Complete_OAuth.git
   cd Complete_OAuth
   ```

3. Add the upstream remote so you can stay in sync:

   ```bash
   git remote add upstream https://github.com/pseudorex/Complete_OAuth.git
   ```

4. Create a virtual environment and install dependencies:

   ```bash
   python -m venv venv
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # macOS / Linux
   source venv/bin/activate

   pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env` and fill in your local configuration values. Never commit your `.env` file or any real secrets.
6. Run the app from the `app/` directory:

   ```bash
   cd app
   uvicorn main:app --reload
   ```

## Fork / Branch / PR Workflow

1. Sync your local `main` branch with upstream:

   ```bash
   git checkout main
   git pull upstream main
   ```

2. Create a descriptive branch from `main`:

   ```bash
   git checkout -b fix/short-description
   # or
   git checkout -b feat/short-description
   # or
   git checkout -b docs/short-description
   ```

3. Make focused, minimal changes related to the issue.
4. Test your changes locally (and add/update tests where applicable).
5. Commit your changes using a clear commit message (see [Commit Style](#commit-style)).
6. Push your branch to your fork:

   ```bash
   git push origin fix/short-description
   ```

7. Open a Pull Request against `pseudorex/Complete_OAuth` `main` using the PR template. Reference the issue number (e.g., `Closes #12`).

## Commit Style

Please follow [Conventional Commits](https://www.conventionalcommits.org/) where possible:

- `fix: resolve KeyError in logout handler`
- `feat: add refresh token endpoint`
- `docs: update Alembic migration instructions`
- `security: prevent hardcoded password for OAuth users`
- `refactor: move hardcoded verification URL to env var`
- `chore: pin dependency versions in requirements.txt`

Keep each commit focused on a single logical change.

## Reporting Bugs & Suggesting Features

- For bugs, use the [Bug Report](.github/ISSUE_TEMPLATE/bug_report.md) issue template.
- For feature requests or enhancements, use the [Feature Request](.github/ISSUE_TEMPLATE/feature_request.md) issue template.
- For **security vulnerabilities**, please avoid posting live credentials or exploit details publicly; open a private security advisory on GitHub if available, or report it responsibly without disclosing secrets.

## Pull Request Checklist

Before submitting your PR, make sure:

- [ ] No secrets, `.env` files, or API keys are included.
- [ ] Changes are scoped to a single issue or feature.
- [ ] Code is tested locally against PostgreSQL and Redis (when relevant).
- [ ] Documentation or `.env.example` is updated if you added/changed behavior or env vars.
