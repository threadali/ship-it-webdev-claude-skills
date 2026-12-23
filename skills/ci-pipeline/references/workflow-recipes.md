# Workflow recipes

Short recipes to copy into the starter workflow. Each one replaces or extends the `steps` list of the test job.

## Python with pytest
```yaml
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version-file: .python-version
          cache: pip
      - run: pip install -r requirements.txt -r requirements-dev.txt
      - run: ruff check .
      - run: pytest -q
```

## PHP with Composer and PHPUnit
```yaml
      - uses: actions/checkout@v4
      - uses: shivammathur/setup-php@v2
        with:
          php-version: "8.3"
          coverage: none
      - run: composer install --no-interaction --prefer-dist
      - run: vendor/bin/phpunit
```
This action comes from outside GitHub, so pin it to a full commit once the pipeline works.

## pnpm
```yaml
      - uses: actions/checkout@v4
      - uses: pnpm/action-setup@v4
      - uses: actions/setup-node@v4
        with:
          node-version-file: .nvmrc
          cache: pnpm
      - run: pnpm install --frozen-lockfile
      - run: pnpm test
```

## A PostgreSQL service for integration tests
Add this to the job, beside `steps`.
```yaml
    services:
      postgres:
        image: postgres:16
        env:
          POSTGRES_PASSWORD: postgres
          POSTGRES_DB: app_test
        ports: ["5432:5432"]
        options: >-
          --health-cmd "pg_isready -U postgres"
          --health-interval 5s
          --health-timeout 5s
          --health-retries 10
    env:
      DATABASE_URL: postgres://postgres:postgres@localhost:5432/app_test
```
The password here is a throwaway for a database that lives for one run. Real secrets come from the secret store.

## Playwright browser tests as a second job
```yaml
  e2e:
    needs: test
    runs-on: ubuntu-24.04
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version-file: .nvmrc
          cache: npm
      - run: npm ci
      - run: npx playwright install --with-deps chromium
      - run: npx playwright test
      - uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: playwright-report
          path: playwright-report
          retention-days: 7
```

## A deploy job that waits for a person
```yaml
  deploy:
    needs: [test]
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    environment: production
    steps:
      - uses: actions/checkout@v4
      - run: ./scripts/deploy.sh
        env:
          DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}
```
The approval comes from the `production` environment. The person adds required reviewers to it in the repository settings. Without that setting the job does not wait.

## A secret used the safe way
```yaml
      - run: ./scripts/notify.sh
        env:
          WEBHOOK_URL: ${{ secrets.WEBHOOK_URL }}
```
The script reads `$WEBHOOK_URL`. The value never appears in the `run` line, so it cannot be echoed by accident when the command is logged.

## Untrusted text used the safe way
```yaml
      - run: ./scripts/check-title.sh "$PR_TITLE"
        env:
          PR_TITLE: ${{ github.event.pull_request.title }}
```

## The same pipeline in GitLab CI
```yaml
stages: [test]
test:
  stage: test
  image: node:22
  timeout: 15 minutes
  cache:
    key:
      files: [package-lock.json]
    paths: [.npm/]
  script:
    - npm ci --cache .npm
    - npm run lint
    - npm test
    - npm run build
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
```
