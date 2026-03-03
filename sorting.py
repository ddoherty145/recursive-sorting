#!python

import random


def random_ints(count, min_value, max_value):
    """Return a list of `count` random integers in the inclusive range
    [`min_value` ... `max_value`]."""
    return [random.randint(min_value, max_value) for _ in range(count)]

