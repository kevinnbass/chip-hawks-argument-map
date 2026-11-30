# The hawks' case for a lasting lead, mapped

One page, `index.html`, served as this repository's GitHub Pages site (its address is in the repository's description). The same
page serves desktop and phone: it is laid out for both and checked at 1,440 and 390 pixels wide.

America's chip hawks argue that keeping advanced chips from China's AI companies turns a lead of months into a lasting one.
Anthropic, an American AI lab that argues for the controls, sets that route out in a paper of May 14, 2026. The page maps it as
two premises beneath the reason given for acting now (China's labs are close behind; transformative AI arrives by about 2028) and
a chain of four links. For each premise and link it gives Anthropic's own words, the figures that bear on it, what supports it and
what cuts against it, with numbered sources.

## How it was made

- Written by Claude, Anthropic's model, as the page itself says. Anthropic argues for the controls and competes with China's labs;
  the page says where its figures carry the argument.
- Every quotation on the page was found word for word in a saved copy of its source by the script that builds the page. The build
  also stops when a quotation ends just where its source goes on with "but", "or", "although" and the like, unless the page prints
  the rest beside it.
- The page refers to a longer verdict by the same project ("the full verdict", its Parts 5 and 6). That verdict is not yet
  published.

## What is here

- `index.html`: the page. It is self-contained (fonts and figures are inside the file).
- `data/sources.tsv`: one line per reference and fact. Columns: `ref` (the number on the page), `source` (as the page lists it),
  `fact` (the fact's id), `saved_copy` (the id of the saved copy of the page; empty for this project's own computations),
  `address`, `saved_utc` and `saved_sha256` (when the copy was saved and the fingerprint of what was saved), `words` (the words
  the page relies on, or for a computation, how it was made).
- `build/`: the script that builds the page and its inputs, so that the page can be rebuilt from this repository alone. See
  `REPRODUCE.md`.
- `LICENSE.md`.

## Rebuild it

With Python 3 and no other packages (tested with Python 3.14): `python3 build/argument_map/build_argument_map.py --check` builds the page
and says whether it is the same, byte for byte, as `index.html`. `REPRODUCE.md` says what the build checks and what it takes as
given.

## Corrections

The page is being revised. The history of this repository shows every change.
