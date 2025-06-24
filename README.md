# ia_gcd

## Overview

The `ia_gcd` module implements the Extended Euclidean Algorithm and the Chinese Remainder Theorem (CRT). It provides mathematical functions that are essential for solving systems of simultaneous congruences, which is particularly useful in number theory and cryptography.

### Features

- **Modular Inverse Calculation**: Computes the modular inverse of a number using the Extended Euclidean Algorithm.
- **Chinese Remainder Theorem**: Solves systems of congruences given by moduli and remainders.
- **Extended GCD**: Provides an extended version of the GCD algorithm to find coefficients that satisfy Bézout's identity.

## Functions

### `mod_inv(a: int, p: int) -> int`

Calculates the modular inverse of `a` modulo `p`.

### `gcd_extended(a: int, b: int) -> Tuple[int, int, int]`

Computes the greatest common divisor (GCD) of `a` and `b`, along with the coefficients of Bézout's identity.

### `crt(num: List[int], rem: List[int]) -> int`

Solves the system of simultaneous congruences given by `num` (the moduli) and `rem` (the remainders).

### `egcd2(a: int, b: int) -> Tuple[Iterable[Tuple[int, int]], int]`

An alternative implementation of the Extended GCD algorithm that returns the counts and remainders during the computation.

## Usage

To use the module, you can run the script directly, which includes example calculations:

```python
if __name__ == '__main__':
    nums = [3, 4, 5]
    rems = [2, 3, 1]
    print(crt(nums, rems))  # Output: 11

    num1 = [5, 7]
    rem1 = [1, 3]
    print("x is", crt(num1, rem1))  # Output: 31

    num2 = [3, 4, 5]
    rem2 = [2, 3, 1]
    print("x is", crt(num2, rem2))  # Output: 11
```

## Author

This module is developed by InnovAnon, Inc.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

-- you.com
