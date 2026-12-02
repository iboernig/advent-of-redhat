# Advent of Red Hat

An advent calendar of Red Hat tech tips. Every December day from the
1st through the 24th opens one door on a bite-sized tip — Podman,
SELinux, Ansible, and 21 more.

The calendar is a dependency-free Python static site generator.

## Layout

```
advent-of-redhat/
├── generate.py       # the whole generator (Python stdlib only)
├── Containerfile     # multi-stage build on Red Hat Hardened Images
├── content/
│   ├── _template.md  # copy this to start a new day
│   └── day-NN.md     # one file per door: frontmatter + markdown
└── site/             # generated output (gitignored)
```

## Write a door

```
python3 generate.py --init 7
```

Then edit `content/day-07.md`. The frontmatter needs `title` and
`tags`; the body supports a small Markdown subset: `#` headings, `-`
lists, fenced code blocks, **bold**, *italic*, `code`, and
[links](https://example.com).

## Build and view

```
python3 generate.py            # build site/
python3 generate.py --serve    # build + serve http://localhost:8765
```

Doors unlock on their real December date (door N unlocks on
December N). While writing, open `http://localhost:8765/?preview`
to see every door regardless of date — preview mode is remembered for
the browser tab, so it carries through to the day pages too; close the
tab to leave preview mode.

## Run it as a container

The Containerfile is a multi-stage build on [Red Hat Hardened Images]
(https://images.redhat.com) — distroless, SLSA Build L3, no-cost, and
pulled anonymously from `registry.access.redhat.com`:

- **Build stage** (`hi/python:3.14-builder`) runs the generator as the
  image's default non-root user (uid 65532) with no network access.
  No root, no package installs — the generator is stdlib-only.
- **Runtime stage** (`hi/python:3.14`) is distroless: no shell, no
  package manager, non-root. Only the generated HTML crosses into it
  — neither the generator nor the markdown sources ship in the final
  image (~116 MB), served by `python3 -m http.server` on port 8080.

```
podman build -t advent-of-redhat .
podman run -p 8080:8080 advent-of-redhat
```

Pick a different Python stream with `--build-arg PYTHON_VERSION=3.12`.

Notes:

- OCI image format (podman's default commit format) has no HEALTHCHECK
  field, so none is baked in. Add one at run time if you want it:
  `podman run -p 8080:8080 --health-cmd "python3 -c 'import urllib.request;urllib.request.urlopen(\"http://127.0.0.1:8080/\")'" advent-of-redhat`
- With rootless podman's default pasta networking, the published port
  may answer on IPv4 only. If `curl http://localhost:8080` fails while
  the container is healthy, try `http://127.0.0.1:8080` — `localhost`
  may be resolving to `::1`.
- `STOPSIGNAL SIGINT` is set because `http.server` ignores SIGTERM as
  PID 1 (the kernel drops unhandled signals to PID 1) but exits
  cleanly on SIGINT.

## License

Apache-2.0 — see [LICENSE](LICENSE).

## Notes

- The unlock check runs client-side in the browser. It is a fun
  calendar, not DRM.
- `YEAR` in `generate.py` pins the calendar to one specific December.
- The only dependency is Python 3.8+.
