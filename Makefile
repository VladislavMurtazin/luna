setup:
	python -m venv .venv
	. .venv/Scripts/activate && pip install -r requirements.txt
	. .venv/Scripts/activate && python -m playwright install

test:
	pytest -v

test-api:
	pytest tests/test_qiwi_api.py -v

allure-results:
	pytest tests/test_qiwi_api.py -v --alluredir=allure-results

allure-report:
	allure generate allure-results -o allure-report --clean
