# Simple Flask App

Aplikacja dydaktyczna we Flasku wyświetlająca powitanie wraz z imieniem w różnych formatach (plain, plain_uppercase, plain_lowercase, json, xml), przygotowana na zajęcia z Continuous Integration, Continuous Delivery i Continuous Deployment.

## Zawartość repozytorium

- hello_world/ — kod źródłowy aplikacji (views.py, formater.py, __init__.py), obsługa parametrów zapytania output oraz name.
- test/ — testy jednostkowe widoków i formatera (test_views.py, test_formater.py).
- Makefile — automatyzacja instalacji zależności (deps), lintingu (lint), testów (test, test_smoke) oraz budowania i publikacji obrazu Dockera (docker_build, docker_run, docker_push).
- Dockerfile — definicja obrazu kontenerowego aplikacji.
- .circleci/config.yml — potok CI/CD realizujący testy, budowanie obrazu, wypchnięcie na Docker Hub oraz wdrożenie do Azure Container Apps.

## Środowisko wirtualne i uruchomienie lokalne

1. Utworzenie i aktywacja środowiska: python3 -m venv .venv && source .venv/bin/activate
2. Instalacja zależności: make deps
3. Uruchomienie aplikacji: make run

Aplikacja domyślnie nasłuchuje na http://127.0.0.1:5000:
- /?output=json — odpowiedź w formacie JSON
- /?output=xml — odpowiedź w formacie XML
- /?name=apolonia&output=json — nadpisanie domyślnego imienia
- /outputs — lista wspieranych formatów

## Testy i analiza statyczna

- make lint
- make test
- make test_smoke

## CI/CD (CircleCI, Docker Hub, Azure Container Apps)

Każdy push do gałęzi master uruchamia w CircleCI workflow basic:
1. build-and-test — instaluje zależności, uruchamia flake8 oraz pytest, buduje obraz Dockera i publikuje go na Docker Hub (emanuelo101/hello-world-printer).
2. deploy-azure — loguje się do Azure (OIDC) i aktualizuje aplikację w Azure Container Apps nowym obrazem.
