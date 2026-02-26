FROM python:3.13.3-slim

# Copy uv binary from official uv image (multi-stage build pattern)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/


WORKDIR /code

# Add virtual environment to PATH so we can use installed packages
ENV PATH="/code/.venv/bin:$PATH"

# Copy dependency files first (better layer caching)
COPY "pyproject.toml" "uv.lock" ".python-version" ./

RUN uv sync --locked
# RUN pip install pandas pyarrow

COPY pipeline.py pipeline.py

# Set entry point
ENTRYPOINT ["python", "pipeline.py" ]