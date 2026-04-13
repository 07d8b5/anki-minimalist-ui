ADDON_NAME := minimalist
BUILD_DIR := dist
PACKAGE := $(BUILD_DIR)/$(ADDON_NAME).ankiaddon
PY_SOURCES := __init__.py deck_browser.py shortcuts.py top_toolbar.py
SOURCES := $(PY_SOURCES) manifest.json README.md

.PHONY: all build clean check

all: build

check:
	python -m py_compile $(PY_SOURCES)

build: $(PACKAGE)

$(BUILD_DIR):
	mkdir -p $(BUILD_DIR)

$(PACKAGE): $(SOURCES) | $(BUILD_DIR)
	$(MAKE) check
	python -m zipfile -c $(PACKAGE) $(SOURCES)

clean:
	rm -rf __pycache__
	rm -f $(PACKAGE)
	rmdir $(BUILD_DIR) 2>/dev/null || true
