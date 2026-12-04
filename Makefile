.PHONY: install generate test lint run clean

install:
	pip install -r requirements.txt

generate:
	antlr4 -Dlanguage=Python3 -visitor -o src/grammar src/grammar/ConfLang.g4

test:
	pytest -v tests/

lint:
	flake8 src tests --max-line-length=80

run:
	python -m src.main -i examples/weather.conf -o out.xml

clean:
	rm -rf out.xml .pytest_cache src/grammar/*.py
