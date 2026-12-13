USERNAME ?= emanuelo101
TAG=$(USERNAME)/hello-world-printer
IMAGE_TAG ?= latest

deps:
	pip install -r requirements.txt; \
	pip install -r test_requirements.txt

lint:
	flake8 hello_world test

run:
	python main.py

.PHONY: test
test:
	PYTHONPATH=. pytest --verbose -s

docker_build:
	docker build -t hello-world-printer .

docker_run: docker_build
	docker run \
		--name hello-world-printer-dev \
		-p 5000:5000 \
		-d hello-world-printer

docker_push: docker_build
	@docker login --username $(USERNAME) --password $${DOCKER_PASSWORD}; \
	docker tag hello-world-printer $(TAG):$(IMAGE_TAG); \
	docker tag hello-world-printer $(TAG):latest; \
	docker push $(TAG):$(IMAGE_TAG); \
	docker push $(TAG):latest; \
	docker logout;

test_smoke:
	curl --fail 127.0.0.1:5000
