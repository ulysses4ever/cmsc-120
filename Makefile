# The checks for the conversion FORK.md sets out. Each prints its problems and
# exits 1 on any; `make check` runs all four.
check: forms docs runs site

forms:
	python3 tools/check_forms.py

docs:
	python3 tools/check_docs.py

runs:
	nix-shell -p jdk25 --run 'tools/check_runs.py'

site:
	tools/check_site.sh

.PHONY: check forms docs runs site
