"""Binary SHA-256 Merkle trees for S-ATLAS WD05.

RFC 9162 sections 2.1.1–2.1.5 define the tree and proof algorithms.
Pass ordered raw event bytes. Indices start at zero. Roots and proof nodes
are lowercase hex. Authenticate the journal identity, size and root separately.
The WD05 empty-prefix and equal-size checks use empty paths.
"""
import hashlib
import re


_EMPTY = hashlib.sha256(b"").hexdigest()


def _uint(n):
    return type(n) is int and 0 <= n < 2**64


def _digest(value):
    return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value) is not None


def _proof(path, size):
    return (isinstance(path, (list, tuple)) and len(path) <= size.bit_length() + 1
            and all(_digest(node) for node in path))


def _leaf(data):
    if not isinstance(data, bytes):
        raise TypeError("Each leaf must be a byte string")
    return hashlib.sha256(b"\x00" + data).digest()


def _nodes(leaves):
    if isinstance(leaves, (bytes, bytearray, str)):
        raise TypeError("Expected an ordered sequence of byte strings")
    return [_leaf(data) for data in leaves]


def _parent(left, right):
    return hashlib.sha256(b"\x01" + left + right).digest()


def _split(n):
    # Largest power of two strictly below n, for n >= 2.
    return 1 << ((n - 1).bit_length() - 1)


def _tree(nodes, start, n):
    if n == 1:
        return nodes[start]
    k = _split(n)
    return _parent(_tree(nodes, start, k), _tree(nodes, start + k, n - k))


def root(leaves):
    """Return the SHA-256 Merkle root of the ordered leaves."""
    nodes = _nodes(leaves)
    return _tree(nodes, 0, len(nodes)).hex() if nodes else _EMPTY


def inclusion(leaves, index):
    """Return a bottom-up proof for the leaf at index."""
    nodes = _nodes(leaves)
    if not _uint(index) or index >= len(nodes):
        raise ValueError("Leaf index outside the tree")

    def path(start, n):
        if n == 1:
            return []
        k = _split(n)
        if index < start + k:
            return path(start, k) + [_tree(nodes, start + k, n - k).hex()]
        return path(start + k, n - k) + [_tree(nodes, start, k).hex()]

    return path(0, len(nodes))


def verify_inclusion(leaf, index, size, path, expected_root):
    """Check a single raw leaf against an authenticated tree head."""
    if not (isinstance(leaf, bytes) and _uint(index) and _uint(size)
            and index < size and _proof(path, size) and _digest(expected_root)):
        return False
    fn, sn = index, size - 1
    value = _leaf(leaf)
    for node in path:
        if sn == 0:
            return False
        sibling = bytes.fromhex(node)
        if fn & 1 or fn == sn:
            value = _parent(sibling, value)
            # A short right edge can skip multiple levels.
            while fn and not (fn & 1):
                fn >>= 1
                sn >>= 1
        else:
            value = _parent(value, sibling)
        fn >>= 1
        sn >>= 1
    return sn == 0 and value.hex() == expected_root


def consistency(leaves, old_size):
    """Prove that the first old_size leaves form a prefix of this tree."""
    nodes = _nodes(leaves)
    if not _uint(old_size) or old_size > len(nodes):
        raise ValueError("Invalid prefix size")
    if old_size == 0:
        return []

    def subproof(start, n, known):
        if start + n == old_size:
            return [] if known else [_tree(nodes, start, n).hex()]
        k = _split(n)
        if old_size <= start + k:
            return subproof(start, k, known) + [_tree(nodes, start + k, n - k).hex()]
        return subproof(start + k, n - k, False) + [_tree(nodes, start, k).hex()]

    return subproof(0, len(nodes), True)


def verify_consistency(old_size, new_size, old_root, new_root, path):
    """Check prefix consistency of two independently authenticated heads.

    A zero-length prefix is vacuous and proves nothing about the new leaves.
    """
    if not (_uint(old_size) and _uint(new_size) and old_size <= new_size
            and _digest(old_root) and _digest(new_root) and _proof(path, new_size)):
        return False
    if old_size == 0:
        return not path and old_root == _EMPTY and (new_size > 0 or new_root == _EMPTY)
    if old_size == new_size:
        return not path and old_root == new_root
    if not path:
        return False
    fn, sn = old_size - 1, new_size - 1
    while fn & 1:
        fn >>= 1
        sn >>= 1
    # A perfect prefix supplies its own first proof node.
    proof = iter(path)
    old = new = bytes.fromhex(old_root if fn == 0 else next(proof))
    for node in proof:
        if sn == 0:
            return False
        sibling = bytes.fromhex(node)
        if fn & 1 or fn == sn:
            old = _parent(sibling, old)
            new = _parent(sibling, new)
            while fn and not (fn & 1):
                fn >>= 1
                sn >>= 1
        else:
            new = _parent(new, sibling)
        fn >>= 1
        sn >>= 1
    return sn == 0 and old.hex() == old_root and new.hex() == new_root
