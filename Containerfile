# Advent of Red Hat — containerized on Red Hat Hardened Images.
#
# Catalog:  https://images.redhat.com
# Registry: registry.access.redhat.com (no login required)
#
# Stage 1 "build"   — runs the site generator as the image's default
#                     non-root user (uid 65532), with no network access.
#                     Works because the generator is stdlib-only and
#                     /tmp is world-writable: no root, no packages.
# Stage 2 "runtime" — distroless Python: no shell, no package manager.
#                     Serves only the generated HTML, as non-root.
#
# Build:  podman build -t advent-of-redhat .
# Run:    podman run -p 8080:8080 advent-of-redhat

ARG PYTHON_VERSION=3.14

# --- build stage ---------------------------------------------------------
FROM registry.access.redhat.com/hi/python:${PYTHON_VERSION}-builder AS build

WORKDIR /tmp
COPY generate.py ./
# NB: a directory source copies its *contents*, so name the destination
# explicitly to keep /tmp/content intact.
COPY content/ ./content/

RUN --network=none ["python3", "generate.py"]

# --- runtime stage -------------------------------------------------------
FROM registry.access.redhat.com/hi/python:${PYTHON_VERSION}

LABEL org.opencontainers.image.title="advent-of-redhat" \
      org.opencontainers.image.description="An advent calendar of Red Hat tech tips" \
      org.opencontainers.image.version="0.1.0" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.base.name="registry.access.redhat.com/hi/python"

# Only the generated HTML crosses into the runtime image — neither the
# generator nor the markdown sources ship in the final container.
COPY --from=build --chown=65532:65532 /tmp/site /site

EXPOSE 8080

# No HEALTHCHECK instruction: OCI image format (podman's default commit
# format) has no such field, so it would be dropped with a warning.
# See the README for adding one at run time instead.

# python -m http.server exits cleanly on SIGINT (it catches
# KeyboardInterrupt) but, as PID 1, ignores SIGTERM — the kernel drops
# unhandled signals to PID 1, so engines fall back to SIGKILL after a
# timeout. SIGINT makes "podman stop" instant and graceful.
STOPSIGNAL SIGINT

# The base image already runs as non-root uid 65532; nothing here
# changes that. http.server binds 0.0.0.0:8080.
ENTRYPOINT ["python3", "-m", "http.server", "8080", "--directory", "/site"]
