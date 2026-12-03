# Matrix Transformation

A C program for dynamic matrix allocation and
column transformation using bitwise NOR operations.

## Features

- Dynamic memory allocation.
- Manual and random matrix initialization.
- Cyclic column shifts.
- Input validation and debug mode.

## Build and run

```bash
make
./matrix_transform 3 3
./matrix_transform 3 2 -m
LAB2DEBUG=1 ./matrix_transform 3 3
```

## Technologies

C11, pointers, dynamic memory, Makefile.

Tested with AddressSanitizer and UndefinedBehaviorSanitizer.
