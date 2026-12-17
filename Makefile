.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1198 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1198 demo
grafico:
	./bin/ara1198 grafico assets/grafico.svg
serve:
	./bin/ara1198 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1198 grafico /tmp/ara1198-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1198-grafico-check.svg
	./bin/ara1198 demo > /dev/null
	./bin/ara1198 plan exemplo/plano.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
