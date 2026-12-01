# Rebuilding the page

    python3 build/argument_map/build_argument_map.py --check

builds the page from `build/` and compares it with `index.html`; it ends "the page on disk is the same as a fresh build" or
stops. Without `--check` it writes `index.html` and `build/argument_map/argument_map.cited.tsv` (the table of every reference,
fact, saved copy and address); on these inputs both come out unchanged, so `git status` stays clean. Python 3, no packages
(tested with Python 3.14, in a fresh clone).

## What the build checks

- Every `{{id}}` in the text names a fact in `build/argument_map/public_inputs/facts.tsv` or `build/argument_map/page_facts.tsv`.
- Every quotation of 12 or more characters stands, word for word, in a passage of the saved copy of a source its passage cites
  (`public_inputs/windows.tsv`), and no quotation stops just where its source goes on with "but", "or", "although" and the like
  (four read exceptions, named in the script). A planted false quotation and a planted cut quotation must be caught, or the build
  stops.
- The numbers drawn in the charts are recomputed from the data files (the lag recounts under `build/data/`, Epoch AI's files and
  the chip tally under `public_inputs/`), and the page's own fits of the lag's direction are recomputed and asserted against the
  words that print them.
- Anchors, reference numbering, a reference in every evidence item and figure note, typography and links (none may carry a key),
  each check with a planted fault.

## What it takes as given

- The facts. Each was read against its saved page in the project's own files; `data/sources.tsv` gives each source's address,
  when the copy was saved and its sha256, so that anyone can check the words against the source.
- The passages in `windows.tsv`: the project's build recorded them from its saved copies of the sources (the matched words, and
  for the cut check the 100 characters after each place a quotation stands). Many sources are press pages that are not ours to
  publish whole.
- Two figures of the project's series, embedded as built (`build/built/`); the map's own copy of the yardsticks chart, which adds
  Artificial Analysis's archived pages and its Progress Index (`build/argument_map/built/`); the recounts of the model lag and the two counts of its direction
  with one model left out (`build/data/`); and the chip tally. Other scripts of the project computed them.
