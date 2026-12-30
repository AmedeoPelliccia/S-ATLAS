"""Run with python -B -m unittest test_merkle05 from the package directory."""
from hashlib import sha256
import unittest

from merkle05 import consistency, inclusion, root, verify_consistency, verify_inclusion


def independent_root(leaves):
    """Reduce pairs level by level and carry the unpaired node upwards."""
    layer = [sha256(b"\x00" + data).digest() for data in leaves]
    while len(layer) > 1:
        pairs = zip(layer[::2], layer[1::2])
        layer = [sha256(b"\x01" + a + b).digest() for a, b in pairs] + (
            layer[-1:] if len(layer) % 2 else [])
    return layer[0].hex() if layer else sha256(b"").hexdigest()


def broken_paths(path):
    yield path + ["00" * 32]
    for i in range(len(path)):
        yield path[:i] + path[i + 1:]
        yield path[:i] + ["00" * 32] + path[i + 1:]


class MerkleProofTests(unittest.TestCase):
    def test_empty_and_singleton(self):
        empty = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        singleton = "6e340b9cffb37a989ca544e6bb780a2c78901d3fb33738768511a30617afa01d"
        self.assertEqual(root([]), empty)
        self.assertEqual(root([b""]), singleton)
        self.assertEqual(inclusion([b""], 0), [])
        self.assertTrue(verify_inclusion(b"", 0, 1, [], singleton))
        self.assertFalse(verify_inclusion(b"", 0, 0, [], empty))
        self.assertEqual(consistency([], 0), [])
        self.assertTrue(verify_consistency(0, 0, empty, empty, []))
        self.assertFalse(verify_consistency(0, 0, empty, singleton, []))
        self.assertFalse(verify_consistency(0, 1, singleton, singleton, []))
        self.assertFalse(verify_consistency(1, 1, singleton, empty, []))

    def test_rfc9162_section_2_1_5(self):
        # Instantiate the RFC's seven symbolic leaves and diagram independently.
        leaves = [bytes([index]) for index in range(7)]

        def branch(x, y):
            return sha256(b"\x01" + x + y).digest()

        a, b, c, d, e, f, j = [sha256(b"\x00" + x).digest() for x in leaves]
        g, h, i = branch(a, b), branch(c, d), branch(e, f)
        k, right = branch(g, h), branch(i, j)
        final = branch(k, right).hex()
        self.assertEqual(root(leaves), final)
        paths = {0: [b, h, right], 3: [c, g, right], 4: [f, j, k], 6: [i, k]}
        for index, siblings in paths.items():
            path = [v.hex() for v in siblings]
            self.assertEqual(inclusion(leaves, index), path)
            self.assertTrue(verify_inclusion(leaves[index], index, 7, path, final))
        proofs = {3: [c, d, g, right], 4: [right], 6: [i, j, k]}
        for count, siblings in proofs.items():
            path = [v.hex() for v in siblings]
            first = independent_root(leaves[:count])
            self.assertEqual(consistency(leaves, count), path)
            self.assertTrue(verify_consistency(count, 7, first, final, path))

    def test_every_leaf_and_prefix(self):
        records = [f"record-{i}".encode() for i in range(34)]
        heads = [independent_root(records[:i]) for i in range(len(records) + 1)]
        for size, head in enumerate(heads):
            leaves = records[:size]
            self.assertEqual(root(leaves), head)
            for index, data in enumerate(leaves):
                path = inclusion(leaves, index)
                self.assertTrue(verify_inclusion(data, index, size, path, head))
                self.assertFalse(verify_inclusion(data + b"!", index, size, path, head))
                for bad in broken_paths(path):
                    self.assertFalse(verify_inclusion(data, index, size, bad, head))
            for old_size in range(size + 1):
                args = old_size, size, heads[old_size], head
                path = consistency(leaves, old_size)
                self.assertTrue(verify_consistency(*args, path))
                for bad in broken_paths(path):
                    self.assertFalse(verify_consistency(*args, bad))

    def test_prior_history_rewrite(self):
        old = [b"a", b"b", b"c"]
        forged = [b"a", b"x", b"c", b"d", b"e"]
        path = consistency(forged, len(old))
        self.assertFalse(verify_consistency(3, 5, root(old), root(forged), path))
        self.assertFalse(verify_consistency(5, 3, root(forged), root(old), []))
        self.assertFalse(verify_inclusion(b"c", 1, 3, inclusion(old, 2), root(old)))

    def test_input_validation(self):
        ab = [b"a", b"b"]
        a, both = root(ab[:1]), root(ab)
        for bad in (None, True, 1.0, -1, 2**64, "1"):
            self.assertFalse(verify_inclusion(b"a", bad, 2, inclusion(ab, 0), both))
            self.assertFalse(verify_consistency(bad, 2, a, both, consistency(ab, 1)))
            with self.assertRaises(ValueError):
                inclusion(ab, bad)
            with self.assertRaises(ValueError):
                consistency(ab, bad)
        for invalid in (["00" * 31], [None], [b"0" * 64], ["0" * 65], ["zz" * 32],
                        [a.upper()], [a + "\n"], None, "[]", {}):
            self.assertFalse(verify_inclusion(b"a", 0, 2, invalid, both))
            self.assertFalse(verify_consistency(1, 2, a, both, invalid))
        with self.assertRaises(ValueError):
            inclusion([], 0)
        with self.assertRaises(ValueError):
            consistency(ab, 3)
        with self.assertRaises(TypeError):
            root(["text"])


if __name__ == "__main__":
    unittest.main()
