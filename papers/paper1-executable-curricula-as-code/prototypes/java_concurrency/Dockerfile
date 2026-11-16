# Pinned container runtime for Java Concurrency prototype
FROM eclipse-temurin:21.0.2_13-jdk-alpine@sha256:7b5f58c73497d398f5b8a6e4d5bb2e97
WORKDIR /workspace

# Copy source and Maven wrapper
COPY src/ ./src/
COPY pom.xml .

# Execute headless test suite
CMD ["./mvnw", "test"]
