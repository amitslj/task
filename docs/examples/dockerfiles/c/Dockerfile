# Multi-stage Dockerfile for C Applications
# Base Image - United Airlines Standard
FROM artifactorycloud.ual.com/eha-base-images/ubuntu:latest AS base

# Set Working Directory
WORKDIR /app

# Install system dependencies and C development tools
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    build-essential \
    gcc \
    g++ \
    make \
    cmake \
    autoconf \
    automake \
    libtool \
    pkg-config \
    git \
    curl \
    wget \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Development Stage - Full toolchain for building
FROM base AS development

# Install additional development tools
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    gdb \
    valgrind \
    cppcheck \
    clang \
    clang-tools \
    llvm \
    doxygen \
    graphviz \
    lcov \
    gcovr \
    && rm -rf /var/lib/apt/lists/*

# Install testing frameworks
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    libcunit1-dev \
    libcheck-dev \
    && rm -rf /var/lib/apt/lists/*

# Set environment variables for development
ENV CC=gcc
ENV CXX=g++
ENV CFLAGS="-Wall -Wextra -std=c11 -O2"
ENV CXXFLAGS="-Wall -Wextra -std=c++17 -O2"

# Build Stage - Compile the application
FROM development AS builder

# Copy source code
COPY . .

# Build script that detects build system and compiles accordingly
RUN chmod +x build.sh && ./build.sh

# Production Stage - Minimal runtime image
FROM artifactorycloud.ual.com/eha-base-images/ubuntu:latest AS production

# Install only runtime dependencies
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    libc6 \
    libgcc-s1 \
    libstdc++6 \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Create non-root user for security
RUN groupadd -r appuser && useradd -r -g appuser appuser

# Set working directory
WORKDIR /app

# Copy built artifacts from builder stage
COPY --from=builder /app/build/bin/* ./bin/
COPY --from=builder /app/build/lib/* ./lib/ 2>/dev/null || true
COPY --from=builder /app/config/* ./config/ 2>/dev/null || true

# Set proper permissions
RUN chown -R appuser:appuser /app && \
    chmod +x ./bin/*

# Switch to non-root user
USER appuser

# Expose default port (adjust as needed)
EXPOSE 8080

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD ./bin/healthcheck || exit 1

# Default command (adjust based on your application)
CMD ["./bin/app"]

# Labels for metadata
LABEL maintainer="Platform Engineering Team <platform@united.com>"
LABEL version="1.0.0"
LABEL description="C Application Container"
LABEL org.opencontainers.image.source="https://github.com/United-Airlines-Org/community-hub"
LABEL org.opencontainers.image.vendor="United Airlines"
LABEL org.opencontainers.image.licenses="Proprietary"