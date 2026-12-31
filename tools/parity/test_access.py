"""Small independent checks on the host-side M207 access and retry models."""
import unittest
from access import feasible, retries


class AccessTests(unittest.TestCase):
    def test_distance_and_order(self):
        # Four vertices require distance >= 2. Only the two ends are large enough.
        small = (0, 0, 3, 5)
        entry = (0, 0, 4, 4)
        rooms = [entry, small, small, entry]
        path = [[1], [0, 2], [1, 3], [2]]
        self.assertEqual(feasible(rooms, path), (2, 2, 0))
        self.assertEqual(feasible(rooms, [[1, 3], [0, 2], [1, 3], [2, 0]]), (2, 0, 0))

    def test_shop_must_leave_an_exit(self):
        entry, narrow, shop = (0, 0, 4, 4), (0, 0, 3, 5), (0, 0, 5, 5)
        rooms = [entry, shop, narrow, entry]
        # An articulation point cannot become a shop without cutting the only route.
        self.assertEqual(feasible(rooms, [[1], [0, 2], [1, 3], [2]]), (3, 4, 0))
        # A second passage allows start 0, exit 3, shop 1. The reverse has no shop.
        self.assertEqual(feasible(rooms, [[1, 2], [0, 2], [0, 1, 3], [2]]), (3, 4, 1))

    def test_retry_chains(self):
        self.assertEqual(retries({}), ({1: 65536}, []))
        self.assertEqual(retries({28149: 23413, 23413: 35929}),
                         ({1: 65534, 2: 1, 3: 1}, [28149, 23413, 35929]))

    def test_cycle_is_fatal(self):
        for transitions in ({7: 7}, {4: 8, 8: 2, 2: 8}):
            with self.assertRaises(ValueError):
                retries(transitions)


if __name__ == "__main__":
    unittest.main()
