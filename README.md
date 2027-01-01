# codepalette

Demo repository for testing [ax-orchestrate](https://github.com/ax-mh/ax-orchestrate): a tiny, dependency-free Python color library with tests and CI.

```bash
python -m unittest discover -s tests -v
```

## Color palette page

Open [`palette.html`](palette.html) in a browser to make a palette of five matching colors: choose a harmony rule, drag the marker on the color wheel, and click a swatch to copy its hex code. It needs no server and no installation.

The tests of the page need [Node](https://nodejs.org). Without it they are skipped, except in CI, where they fail.
