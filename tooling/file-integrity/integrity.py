import hashlib


def checked(path, size, digest):
    with path.open("rb") as stream:
        data = stream.read(size + 1)
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"unexpected bytes in {path}")
    return data


def verify_tree(paths, scratch):
    actual = {p.relative_to(scratch).as_posix() for p in scratch.rglob("*") if not p.is_dir()}
    if actual != paths.keys():
        raise ValueError("unexpected scratch file set")
    for key, pin in paths.items():
        checked(scratch / key, *pin)
