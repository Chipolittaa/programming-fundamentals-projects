# Bitwise and Logical Operations

A C program that reverses the bit order of an unsigned 64-bit integer.

## Features

- Bitwise shifts, masking, and OR operations.
- 64-bit unsigned integers (`uint64_t`).
- Input validation and overflow detection.
- Pseudorandom input generation.

## Build and Run

Requirements: GCC (C11), Make.

```bash
make
./bit_reverse 13
```

Run without arguments to generate a random number:

```bash
./bit_reverse
```

Remove build artifacts:

```bash
make clean
```

## Example

```text
Input:  00000000 00000000 00000000 00000000 00000000 00000000 00000000 00001101
Output: 10110000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
```

## Technologies

C, Linux, GCC, Make.
