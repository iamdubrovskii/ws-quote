ARG PYTHON_VERSION
FROM python:${PYTHON_VERSION}

WORKDIR /db
ENV PYTHONPATH=/db

# Configure poetry
RUN pip install poetry
RUN poetry config virtualenvs.create false

# Install dependencies
COPY db/README.md db/pyproject.toml db/poetry.lock ./
RUN poetry install --no-root --no-directory  # install only 3rd party deps

# Copy db code
COPY db/db ./db

# We should run install again to install ["db"] packages itself
# https://python-poetry.org/docs/faq/#poetry-busts-my-docker-cache-because-it-requires-me-to-copy-my-source-files-in-before-installing-3rd-party-dependencies
RUN poetry install

# Run Alembic migration
CMD ["python3", "-m", "alembic", "--config", "db/postgres/alembic.ini", "upgrade", "head"]
