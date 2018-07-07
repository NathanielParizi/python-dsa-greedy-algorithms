# Greedy algorithms in Python

Track the farthest reachable index in an array of nonnegative jump lengths.

## Worked test case

```python
import unittest
from solution import reachable

class Example(unittest.TestCase):
    def test_example(self):
        self.assertTrue(reachable([2, 0, 1, 0]))
```

## Big O complexity

O(n) time and O(1) space.

## Run the tests

```sh
python3 -m unittest -v
```
