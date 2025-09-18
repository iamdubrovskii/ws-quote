ARG PYTHON_VERSION
FROM python:${PYTHON_VERSION}

WORKDIR /ws_quote/task
ENV PYTHONPATH=/ws_quote/task

# Configure poetry
RUN pip install poetry
RUN poetry config virtualenvs.create false

# Install dependencies
COPY db/README.md db/pyproject.toml db/poetry.lock ../db/
COPY task/README.md task/pyproject.toml task/poetry.lock ./
RUN poetry install --no-root --no-directory  # install only 3rd party deps

# Copy dependency files
COPY db/db ../db/db

# Copy task code
COPY task/task ./task

# We should run install again to install ["db", "task"] packages itself
# https://python-poetry.org/docs/faq/#poetry-busts-my-docker-cache-because-it-requires-me-to-copy-my-source-files-in-before-installing-3rd-party-dependencies
RUN poetry install

# Run Tasks
CMD ["python3", "task/main.py"]
