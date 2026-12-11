# Hermetic container definition pinned by digest
FROM python:3.11.8-slim-bookworm@sha256:7b5f58c73497d398f5b8a6e4d5bb2e97
WORKDIR /workspace

# Install dependencies using immutable cryptographic hash verification
COPY requirements.lock .
RUN pip install --no-cache-dir --require-hashes -r requirements.lock

# Copy reference implementation and test suite
COPY solution/ ./solution/
COPY tests/ ./tests/

# Execute headless verification suite
CMD ["pytest", "tests/"]
