.PHONY: init
init:
	cp -n .env.example .env 2> /dev/null || :  # suppress the exit code and the error message when file exists


# =========================================================================== #


.PHONY: init
run: init
	docker compose up --build -d


# =========================================================================== #


.PHONY: down
down:
	docker compose down


# =========================================================================== #

.PHONY: test
test:
	poetry install
	poetry shell
	poetry run pytest


# =========================================================================== #


.PHONY: update-requirements
update-requirements:
	poetry update --directory=db
	sleep 1
	poetry update --directory=task
	sleep 1
	poetry update --directory=app
	sleep 1
	poetry update


# ========================================================================== #


.PHONY: install-requirements
install-requirements:
	poetry install --directory=db
	sleep 1
	poetry install --directory=task
	sleep 1
	poetry install --directory=app
	sleep 1
	poetry install
