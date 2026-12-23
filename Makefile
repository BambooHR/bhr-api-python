# Makefile for BambooHR API Python SDK

# Default OpenAPI spec path - defaults to the committed spec; override with OPENAPI_SPEC_PATH=...
OPENAPI_SPEC_PATH ?= specs/public.yaml

# Generator input derived from OPENAPI_SPEC_PATH by scripts/normalize_spec.py (gitignored)
NORMALIZED_SPEC_PATH = .sdk-update/normalized-spec.json

# OpenAPI Generator Docker image
OPENAPI_GENERATOR_IMAGE ?= openapitools/openapi-generator-cli:v7.16.0

# Python interpreter
PYTHON ?= python3

# Package information
PACKAGE_NAME = bamboohr_sdk
# Read from pyproject.toml so that a version bump there reaches the generated code
PACKAGE_VERSION := $(shell sed -n 's/^version = "\(.*\)"/\1/p' pyproject.toml)
PROJECT_NAME = bamboohr-sdk
PACKAGE_URL = https://www.bamboohr.com/
DEVELOPER_URL = https://github.com/BambooHR/bhr-api-python
DEVELOPER = BambooHR
LICENSE_NAME = MIT

.PHONY: help generate clean cleanup-obsolete generate-error-docs test lint typecheck format classify-semver smoke-test sync-accessors check-accessors

help:
	@echo "BambooHR API Python SDK - Available commands:"
	@echo "  make generate          - Generate SDK code from OpenAPI spec"
	@echo "  make generate OPENAPI_SPEC_PATH=/path/to/spec.yaml - Generate using a custom spec path"
	@echo "  make clean             - Remove generated files"
	@echo "  make cleanup-obsolete  - Manually run cleanup of obsolete files"
	@echo "  make test              - Run tests"
	@echo "  make lint              - Run ruff linter"
	@echo "  make format            - Run ruff formatter"
	@echo "  make typecheck         - Run mypy type checker"
	@echo "  make sync-accessors    - Regenerate client accessors from generated APIs"
	@echo "  make check-accessors   - Verify client accessors are in sync (CI)"
	@echo "  make classify-semver OLD=old.yaml NEW=new.yaml [APPLY=true] - Classify semver bump"

generate:
	@echo "Generating Python SDK from OpenAPI spec at $(OPENAPI_SPEC_PATH)..."
	@if [ ! -f "$(OPENAPI_SPEC_PATH)" ]; then \
		echo "Error: OpenAPI spec file not found at $(OPENAPI_SPEC_PATH)"; \
		echo "Please specify the correct path with OPENAPI_SPEC_PATH=/path/to/spec.yaml"; \
		exit 1; \
	fi
	@if [ -z "$(PACKAGE_VERSION)" ]; then \
		echo "Error: could not read the version from pyproject.toml"; \
		exit 1; \
	fi
	@# Backup the current FILES manifest for cleanup comparison
	@if [ -f ".openapi-generator/FILES" ]; then \
		cp .openapi-generator/FILES .openapi-generator/FILES.old; \
	fi
	@# Rewrite nullable unions the generator can't handle (scratch copy only)
	$(PYTHON) scripts/normalize_spec.py "$(OPENAPI_SPEC_PATH)" "$(NORMALIZED_SPEC_PATH)"
	docker run --rm \
		--user "$(shell id -u):$(shell id -g)" \
		-v "$(PWD):/local" \
		-v "$(PWD)/$(NORMALIZED_SPEC_PATH):/tmp/spec.json:ro" \
		$(OPENAPI_GENERATOR_IMAGE) generate \
		-i /tmp/spec.json \
		-g python \
		-t /local/templates-python \
		-o /local \
		--global-property modelTests=false \
		--additional-properties=packageName=$(PACKAGE_NAME),packageVersion=$(PACKAGE_VERSION),projectName=$(PROJECT_NAME),packageUrl=$(PACKAGE_URL),developerOrganization=$(DEVELOPER),developerOrganizationUrl=$(DEVELOPER_URL),licenseName=$(LICENSE_NAME)
	$(PYTHON) scripts/post_generate.py
	@echo "SDK generation complete!"

cleanup-obsolete:
	@echo "Running cleanup of obsolete files..."
	$(PYTHON) scripts/cleanup_obsolete_files.py
	@echo "Cleanup complete!"

generate-error-docs:
	@echo "Updating exception classes and documentation..."
	$(PYTHON) scripts/update_error_docs.py
	@echo "Error docs update complete!"

clean:
	@echo "Cleaning generated files..."
	@# Preserve hand-written API files before wiping the directory
	@mkdir -p /tmp/bhr-sdk-preserve
	@if [ -f bamboohr_sdk/api/manual_api.py ]; then \
		cp bamboohr_sdk/api/manual_api.py /tmp/bhr-sdk-preserve/; \
	fi
	rm -rf bamboohr_sdk/api bamboohr_sdk/models docs test .openapi-generator
	@# Recreate empty directories with __init__.py
	mkdir -p bamboohr_sdk/api bamboohr_sdk/models
	echo '"""Auto-generated API classes from OpenAPI specification."""' > bamboohr_sdk/api/__init__.py
	echo '"""Auto-generated data models from OpenAPI specification."""' > bamboohr_sdk/models/__init__.py
	@# Restore hand-written API files
	@if [ -f /tmp/bhr-sdk-preserve/manual_api.py ]; then \
		cp /tmp/bhr-sdk-preserve/manual_api.py bamboohr_sdk/api/; \
		rm -rf /tmp/bhr-sdk-preserve; \
	fi
	@echo "Clean complete!"

test:
	@echo "Running tests..."
	$(PYTHON) -m pytest
	@echo "Running classify_semver.sh unit tests..."
	@bash scripts/tests/test_classify_semver.sh
	@echo "Tests complete!"

lint:
	@echo "Running ruff linter..."
	$(PYTHON) -m ruff check bamboohr_sdk/ tests/
	@echo "Lint complete!"

format:
	@echo "Running ruff formatter..."
	$(PYTHON) -m ruff format bamboohr_sdk/ tests/
	$(PYTHON) -m ruff check --fix bamboohr_sdk/ tests/
	@echo "Format complete!"

sync-accessors:
	@echo "Syncing client API accessors with generated APIs..."
	$(PYTHON) scripts/sync_accessors.py
	@echo "Accessor sync complete!"

check-accessors:
	@echo "Checking client API accessors are in sync..."
	$(PYTHON) scripts/sync_accessors.py --check
	@echo "Accessor check complete!"

typecheck:
	@echo "Running mypy type checker..."
	$(PYTHON) -m mypy bamboohr_sdk/
	@echo "Type check complete!"

classify-semver:
	@if [ -z "$(OLD)" ] || [ -z "$(NEW)" ]; then \
		echo "Usage: make classify-semver OLD=old.yaml NEW=new.yaml [APPLY=true]"; \
		exit 1; \
	fi
	@APPLY_FLAG=""; \
	if [ "$(APPLY)" = "true" ]; then APPLY_FLAG="--apply"; fi; \
	bash scripts/classify_semver.sh $$APPLY_FLAG $(OLD) $(NEW)

smoke-test:
	@echo "Running import smoke test..."
	$(PYTHON) scripts/smoke_test.py
	@echo "Smoke test complete!"
