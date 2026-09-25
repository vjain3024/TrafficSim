"""
View the data and keys inside a .npy (or .npz) file.

Usage:
    python view_npy.py yourfile.npy
or set FILE below and just run it.
"""
import sys
import numpy as np

FILE = "raw_run_data/run_1lane_oneway_5cars.npy"
MAX_ITEMS = 10          # how many items/keys to preview at each level
MAX_DEPTH = 4           # how deep to go into nested dicts/lists

np.set_printoptions(threshold=50, edgeitems=3, linewidth=120)


def describe(x):
    """One-line summary of an object."""
    if isinstance(x, np.ndarray):
        return f"ndarray  shape={x.shape}  dtype={x.dtype}"
    if isinstance(x, (list, tuple)):
        return f"{type(x).__name__}  len={len(x)}"
    if isinstance(x, dict):
        return f"dict  {len(x)} keys"
    return type(x).__name__


def show(x, name="data", depth=0):
    pad = "    " * depth
    print(f"{pad}{name}: {describe(x)}")

    if depth >= MAX_DEPTH:
        print(f"{pad}    ... (max depth reached)")
        return

    # Unwrap 0-d object arrays (how a dict saved with np.save comes back)
    if isinstance(x, np.ndarray) and x.dtype == object and x.shape == ():
        show(x.item(), name + ".item()", depth + 1)
        return

    if isinstance(x, dict):
        keys = list(x.keys())
        print(f"{pad}    keys: {keys[:50]}{' ...' if len(keys) > 50 else ''}")
        for k in keys[:MAX_ITEMS]:
            show(x[k], f"[{k!r}]", depth + 1)
        if len(keys) > MAX_ITEMS:
            print(f"{pad}    ... {len(keys) - MAX_ITEMS} more keys")

    elif isinstance(x, (list, tuple)) or (isinstance(x, np.ndarray) and x.dtype == object):
        for i, item in enumerate(x[:MAX_ITEMS]):
            show(item, f"[{i}]", depth + 1)
        if len(x) > MAX_ITEMS:
            print(f"{pad}    ... {len(x) - MAX_ITEMS} more items")

    elif isinstance(x, np.ndarray):
        if x.size and np.issubdtype(x.dtype, np.number):
            print(f"{pad}    min={x.min()}  max={x.max()}  mean={x.mean():.4g}")
        for line in str(x).splitlines():
            print(f"{pad}    {line}")

    else:
        text = repr(x)
        print(f"{pad}    {text[:300]}{' ...' if len(text) > 300 else ''}")


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else FILE
    data = np.load(path, allow_pickle=True)   # only use on files you trust

    if isinstance(data, np.lib.npyio.NpzFile):  # .npz = several named arrays
        print(f"{path}: .npz with keys {data.files}\n")
        for k in data.files:
            show(data[k], k)
            print()
    else:
        show(data, path)
