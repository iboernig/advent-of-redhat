# Advent of Red Hat

An advent calendar of Red Hat tech tips. Every December day from the
1st through the 24th opens one door on a bite-sized tip — Podman,
SELinux, Ansible, and 21 more.

The calendar is a dependency-free Python static site generator.

## Layout

```
advent-of-redhat/
├── generate.py       # the whole generator (Python stdlib only)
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
to see every door regardless of date.

## Notes

- The unlock check runs client-side in the browser. It is a fun
  calendar, not DRM.
- `YEAR` in `generate.py` pins the calendar to one specific December.
- The only dependency is Python 3.8+.
