.PHONY: init env clean

PYTHON = .venv/bin/python
PIP = .venv/bin/pip

init: env
	@echo "🎨 Generating visualizations..."
	@cd LinearAlgebra && ../$(PYTHON) _code/generate_all_visualizations.py

env:
	@if [ ! -d ".venv" ]; then \
		echo "🐍 Creating virtual environment..."; \
		python3 -m venv .venv; \
		echo "📦 Installing dependencies..."; \
		$(PIP) install -r requirements.txt; \
	fi

clean:
	rm -rf .venv
	rm -rf LinearAlgebra/__pycache__
	rm -rf LinearAlgebra/_code/__pycache__
