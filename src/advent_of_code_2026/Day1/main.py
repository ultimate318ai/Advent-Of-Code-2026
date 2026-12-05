import bisect
import itertools
import pathlib
from functools import reduce
from operator import mul
from typing import NamedTuple

from advent_of_code_2026.common import read_from_file

file_path = (pathlib.Path(__file__).parent / "input.txt").absolute()
input_content = sorted(read_from_file(file_path))


class ElementTuple(NamedTuple):
    element: int
    count_in_input: int


biggest_element_list: list[ElementTuple] = []
print(input_content)
while len(input_content) > 0:
    element = input_content[0]
    input_slice = list(itertools.takewhile(lambda x, e=element: x == e, input_content))
    print(input_slice)

    bisect.insort(
        biggest_element_list,
        ElementTuple(int(element), len(input_slice)),
        key=lambda x: x.count_in_input,
    )

    input_content = input_content[len(input_slice) :]

print(reduce(mul, (e.element for e in biggest_element_list[-3:])))
