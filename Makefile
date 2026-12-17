.PHONY: ingest run test
ingest:
	python -m ic.ingest
run:
	python -m ic.pipeline
test:
	python -m pytest -q tests
