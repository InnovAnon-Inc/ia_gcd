
from typing import Tuple, Iterable, List
from itertools import starmap
from functools import reduce
from operator import __add__, __mul__

from bitarray import bitarray

import sys
import os


def mod_inv(a:int, p:int)->int:
    assert p, f'a={a}'
    chk1, x1, _ = gcd_extended (a, p)
    return (x1 % p + p) % p

def gcd_extended(a:int, b:int)->Tuple[int,int,int]:
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = gcd_extended(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def crt(num:List[int], rem:List[int])->int:
    prod = reduce(__mul__, num)


    assert len(num) == len(rem)
    prod_I  = list(map(lambda n: prod // n, num))
    assert len(prod_I) == len(num)
    inv_I   =  starmap(lambda prod_i, n: gcd_extended(prod_i, n)[1], zip(prod_I, num))
    results =  starmap(lambda a, b, c: a * b * c, zip(rem, prod_I, inv_I))
    result1 =   reduce(__add__, results)

    return result1 % prod

def egcd2(a:int, b:int)->Tuple[Iterable[Tuple[int,int]],int]:
    counts     = []
    remainders = []
    divisor    = a
    remainders.append(b)
    level = 0
    while True:
        counts    .append(divisor // remainders[level])
        remainders.append(divisor %  remainders[level])
        divisor = remainders[level]
        level   = level + 1
        if remainders[level] <= 1:
            break
    counts.append(divisor)
    assert len(remainders) == len(counts)
    assert len(remainders) == level + 1
    return zip(remainders, counts), level

if __name__ == '__main__':

    nums = [3, 4, 5]
    rems = [2, 3, 1]
    print(crt(nums, rems))

    num1 = [5, 7]
    rem1 = [1, 3]
    print("x is", crt(num1, rem1))

    num2 = [3, 4, 5]
    rem2 = [2, 3, 1]
    print("x is", crt(num2, rem2))

__author__:str = 'InnovAnon, Inc.' # NOQA

