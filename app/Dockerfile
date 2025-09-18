ARG PYTHON_VERSION
FROM python:${PYTHON_VERSION}

WORKDIR /ws_quote/app
ENV PYTHONPATH=/ws_quote/app

# Configure poetry
RUN pip install poetry
RUN poetry config virtualenvs.create false

# Install dependencies
COPY db/README.md db/pyproject.toml db/poetry.lock ../db/
COPY app/README.md app/pyproject.toml app/poetry.lock ./
RUN poetry install --no-root --no-directory  # install only 3rd party deps

# Copy dependency files
COPY db/db ../db/db
COPY resource ../resource

# Copy app code
COPY app/app ./app

# We should run install again to install ["db", "app"] packages itself
# https://python-poetry.org/docs/faq/#poetry-busts-my-docker-cache-because-it-requires-me-to-copy-my-source-files-in-before-installing-3rd-party-dependencies
RUN poetry install

# Run FastAPI App in production mode
CMD ["fastapi", "run", "--port", "8080", "--workers", "2", "app/main.py"]
