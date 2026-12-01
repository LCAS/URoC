# URoC developer commands. Run `make help` for a list.
# Uses the local virtual environment in .venv when it exists (create it with
# `make setup`); CI sets PY to the runner's Python instead.
PY ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)
UROC = $(PY) -m uroc
export NO_MKDOCS_2_WARNING = 1

EXT = tooling/vscode-uroc

.PHONY: help setup validate generate check-generated test check programme-reports profile-reports report report-html site serve clean extension extension-install extension-test

help: ## List the available commands
	@grep -E '^[a-z][a-z0-9-]*:.*## ' Makefile | sed 's/:.*## /\t/' | expand -t 22

setup: ## Create .venv, install the tools, Mermaid and Chromium for PDFs
	python3 -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -e '.[pdf,docs,dev]'
	npm ci
	.venv/bin/playwright install chromium

validate: ## Check schemas, ids, references, cycles, crosswalks, READMEs and docs
	$(UROC) validate

generate: ## Update generated tables, Mermaid diagrams and synced agent rules
	$(UROC) generate

check-generated: ## Fail if generated content is out of date
	$(UROC) generate --check

test: ## Run the tooling tests
	$(PY) -m pytest -q

check: validate check-generated test ## Everything CI checks on a pull request

programme-reports: ## Coverage and evidence-matrix reports for every programme mapping
	$(UROC) programme --out build/programmes

profile-reports: ## Needs and programme fit for every job profile
	$(UROC) profile --out build/profiles

report: ## Build the BoK and programme reports as Markdown, HTML and PDF in build/report
	$(UROC) report --out build/report

report-html: ## Same as report, without PDF rendering
	$(UROC) report --out build/report --no-pdf

site: ## Build the documentation website into build/site
	$(UROC) site --out build/site_src
	$(PY) -m mkdocs build --strict -f mkdocs.yml

serve: ## Preview the documentation website locally
	$(UROC) site --out build/site_src
	$(PY) -m mkdocs serve -f mkdocs.yml

extension: ## Build the VS Code extension into build/uroc-<version>.vsix
	cd $(EXT) && npm ci --no-audit --no-fund && npm run package

extension-install: extension ## Build the VS Code extension and install it with the code command
	code --install-extension $$(ls -t build/uroc-*.vsix | head -1) --force

extension-test: ## Unit tests of the VS Code extension
	cd $(EXT) && npm ci --no-audit --no-fund && npm test

clean: ## Remove build outputs
	rm -rf build
