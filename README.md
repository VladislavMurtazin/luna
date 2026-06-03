# Тестовое задание по QIWI Wallet Personal API

[![CI](https://github.com/VladislavMurtazin/luna/actions/workflows/ci.yml/badge.svg)](https://github.com/VladislavMurtazin/luna/actions/workflows/ci.yml)
[![Allure Report](https://img.shields.io/badge/Allure-Report-8A2BE2)](https://vladislavmurtazin.github.io/luna/)

Production-like шаблон автоматизации для тестового задания:
- проверка доступности сервиса,
- проверка баланса (`balance > 0`),
- создание платежа на 1 RUB,
- исполнение созданного платежа.

Даже если API работает нестабильно (как указано в задании), фреймворк дает предсказуемую диагностику и строгие контрактные проверки для успешных ответов.

## Стек

- Python 3.11+
- Pytest
- Playwright (`APIRequestContext`) для API-тестов
- JSON Schema (`jsonschema`) для контрактной валидации
- Pydantic для типизированных response-моделей
- Allure (`allure-pytest`) для подробных отчетов
- GitHub Actions для CI
- Postman-коллекция для ручного/демо прогона

## Структура проекта

```text
.
├── .github/workflows/ci.yml
├── postman_collection_qiwi_wallet.json
├── requirements.txt
├── pytest.ini
├── .env.example
├── Makefile
├── src
│   ├── config.py
│   ├── qiwi_client.py
│   ├── schemas.py
│   ├── core
│   │   └── status_codes.py
│   ├── clients
│   │   ├── base.py
│   │   ├── funding_sources.py
│   │   ├── payment_history.py
│   │   └── payments.py
│   ├── contracts
│   │   ├── schemas.py
│   │   └── validator.py
│   ├── facades
│   │   └── qiwi_api.py
│   ├── factories
│   │   └── payment_factory.py
│   └── ui/pages
│       ├── base_page.py
│       └── qiwi_home_page.py
└── tests
    ├── conftest.py
    ├── test_qiwi_api.py
    └── ui/test_ui_smoke.py
```

## Ключевые архитектурные решения

- `src/clients/*`: доменные API-клиенты по зонам ответственности (`payment_history`, `funding_sources`, `payments`).
- `src/facades/qiwi_api.py`: фасад, который собирает доменные клиенты в единый интерфейс.
- `src/factories/payment_factory.py`: фабрика payload-ов для платежей (без дублирования в тестах и клиенте).
- `src/qiwi_client.py`: thin-wrapper для обратной совместимости и единой точки инициализации `APIRequestContext`.
- `src/contracts/schemas.py`: JSON Schema-описания контрактов.
- `src/contracts/validator.py`: универсальная проверка схем.
- `src/models/api_models.py`: типизированные pydantic-модели успешных ответов.
- `src/schemas.py`: двойная валидация (JSON Schema + pydantic) и бизнес-ассерты.
- `src/core/status_codes.py`: централизованные ожидаемые статус-коды.
- `tests/test_qiwi_api.py`: бизнес-сценарии с Allure-метками.
- `tests/ui/`: заготовка для UI-части (базовый POM).

## Установка

1. Создайте и активируйте виртуальное окружение:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

2. Установите зависимости:

```bash
pip install -r requirements.txt
python -m playwright install
```

3. Настройте окружение:

```bash
copy .env.example .env
```

Заполните реальные значения в `.env`:
- `QIWI_TOKEN`
- `QIWI_WALLET`
- `QIWI_TARGET_WALLET`
- при необходимости `QIWI_BASE_URL`, `QIWI_TIMEOUT_MS`

## Запуск тестов

```bash
pytest -v
```

Только API-тесты:

```bash
pytest tests/test_qiwi_api.py -v
```

По маркерам:

```bash
pytest -m smoke -v
pytest -m regression -v
```

## Allure-отчеты

Сгенерировать сырые результаты:

```bash
pytest tests/test_qiwi_api.py -v --alluredir=allure-results
```

Собрать HTML-отчет (если установлен Allure CLI):

```bash
allure generate allure-results -o allure-report --clean
```

## CI (GitHub Actions)

Файл workflow: `.github/workflows/ci.yml`

Шаги пайплайна:
- checkout,
- setup Python 3.11,
- установка зависимостей + Playwright browser,
- compile/syntax validation,
- запуск API-тестов с выгрузкой Allure,
- загрузка `allure-results` artifact.

### Запуск тестов прямо из GitHub UI

1. Откройте вкладку `Actions` в репозитории.
2. Откройте workflow `CI`.
3. Нажмите `Run workflow`.
4. Выберите suite:
   - `api` (по умолчанию),
   - `smoke`,
   - `regression`.
5. Нажмите `Run workflow` и дождитесь завершения.

### Где смотреть отчеты

- Сырые результаты и HTML доступны в artifacts workflow:
  - `allure-results`
  - `allure-html`
- Публикуемый отчет (GitHub Pages): `https://vladislavmurtazin.github.io/luna/`

> GitHub Pages нужно включить один раз в настройках репозитория (`Pages -> Source: Deploy from a branch`, ветка `gh-pages`).

Secrets, которые нужно настроить в репозитории:
- `QIWI_BASE_URL`
- `QIWI_WALLET`
- `QIWI_TOKEN`
- `QIWI_TARGET_WALLET`

## Покрытые сценарии

1. **Service availability**
   - `GET /payment-history/v2/persons/{wallet}/payments?rows=10`
   - проверка допустимого набора статусов + JSON Schema-контракт при `200`.

2. **Balance check**
   - `GET /funding-sources/v2/persons/{wallet}/accounts`
   - JSON Schema-контракт + бизнес-проверка `max(real_balance) > 0` при `200`.

3. **Create payment for 1 RUB**
   - `POST /sinap/api/v2/terms/99/payments`
   - строгие проверки суммы/валюты + валидация схемы при успешном ответе.

4. **Execute created payment**
   - смоделированная фаза исполнения с тем же `id`;
   - проверка ожидаемых статусов + контракт и связность ответа.

## Postman

Импортируйте `postman_collection_qiwi_wallet.json`.

Переменные:
- `baseUrl`
- `wallet`
- `token`
- `targetWallet`
- `createdPaymentId`

## Документация-источник

- [QIWI Wallet Personal API docs](https://developer.qiwi.com/ru/qiwi-wallet-personal/#intro)
