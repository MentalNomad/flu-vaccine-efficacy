# File integrity review

This standalone Python module checks a fixed set of files in a trusted,
stable directory. It uses only the standard library.

* `checked(path, size, digest)` returns the bytes of a file if its length
  and lowercase SHA-256 digest match. A mismatch raises `ValueError`.
* `verify_tree(paths, scratch)` checks the set of relative file names
  and each file's bytes. Keys use forward slashes. Values are pairs of
  byte lengths and SHA-256 digests. Empty directories do not count.

Use a trusted manifest, bounded nonnegative sizes, regular files and a
directory without links or concurrent writers. These functions do not
authenticate the manifest, enforce path containment or prevent races.

## Run the tests

From this folder with Python 3.10 or later, run
`python -I -S -B -m unittest discover -s . -p test_integrity.py -v`.
Tests create small temporary files and remove them on completion.

## Provenance

The two functions in `integrity.py` are unchanged from the project's historical archive verification utility. `test_integrity.py` runs them against synthetic files only. This directory has no simulator dependencies or data.
