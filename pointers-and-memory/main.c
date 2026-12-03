#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <errno.h>
#include <limits.h>
#include <inttypes.h>
#include <time.h>

void print_error(const char *message) {
    fprintf(stderr, "Error: %s\n", message);
    exit(EXIT_FAILURE);
}

uint32_t **allocate_matrix(int rows, int cols) {
    if ((size_t)cols > SIZE_MAX / sizeof(uint32_t *) ||
        (size_t)rows > SIZE_MAX / sizeof(uint32_t)) {
        print_error("Matrix size overflow.");
    }

    uint32_t **matrix = malloc((size_t)cols * sizeof(uint32_t *));
    if (!matrix) {
        print_error("Matrix allocation failed.");
    }
    for (int i = 0; i < cols; i++) {
        matrix[i] = malloc(rows * sizeof(uint32_t));
        if (!matrix[i]) {
            for (int j = 0; j < i; j++) {
                free(matrix[j]);
            }
            free(matrix);
            print_error("Column allocation failed.");
        }
    }
    return matrix;
}

void free_matrix(uint32_t **matrix, int cols) {
    for (int i = 0; i < cols; i++) {
        free(matrix[i]);
    }
    free(matrix);
}

void print_matrix(uint32_t **matrix, int rows, int cols) {
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < cols; j++) {
            printf("%u ", matrix[j][i]);
        }
        printf("\n");
    }
}

void fill_matrix_random(uint32_t **matrix, int rows, int cols) {
    srand(time(NULL));
    for (int i = 0; i < cols; i++) {
        for (int j = 0; j < rows; j++) {
            matrix[i][j] = rand();
        }
    }
}

void fill_matrix_manual(uint32_t **matrix, int rows, int cols) {
    printf("Enter matrix elements (%d rows, %d columns):\n", rows, cols);

    for (int i = 0; i < cols; i++) {
        for (int j = 0; j < rows; j++) {
            char buffer[64];
            char *end;

            if (scanf("%63s", buffer) != 1 || buffer[0] == '-') {
                free_matrix(matrix, cols);
                print_error("Invalid matrix element.");
            }

            errno = 0;
            uintmax_t value = strtoumax(buffer, &end, 10);

            if (errno != 0 || end == buffer || *end != '\0' ||
                value > UINT32_MAX || strlen(buffer) == 63) {
                free_matrix(matrix, cols);
                print_error("Invalid matrix element.");
            }

            matrix[i][j] = (uint32_t)value;
        }
    }
}

uint32_t compute_column_characteristic(uint32_t *column, int rows) {
    uint32_t result = ~0;
    for (int i = 0; i < rows; i++) {
        result = ~(result | column[i]);
    }
    return result;
}

void cyclic_shift_column(uint32_t *column, int rows, int shift) {
    shift = shift % rows;
    if (shift == 0) return;

    uint32_t *temp = malloc(rows * sizeof(uint32_t));
    if (!temp) {
        print_error("Shift allocation failed.");
    }

    for (int i = 0; i < rows; i++) {
        temp[((size_t)i + (size_t)shift) % (size_t)rows] = column[i];
    }

    for (int i = 0; i < rows; i++) {
        column[i] = temp[i];
    }

    free(temp);
}

void transform_matrix(uint32_t **matrix, int rows, int cols) {
    const char *debug = getenv("LAB2DEBUG");
    int debug_mode = debug && strcmp(debug, "1") == 0;

    for (int i = 0; i < cols; i++) {
        uint32_t characteristic = compute_column_characteristic(matrix[i], rows);
        uint32_t high_byte = characteristic >> 24;
        int shift = 0;

        while (high_byte != 0) {
            shift += high_byte & 1u;
            high_byte >>= 1;
        }

        if (debug_mode) {
            printf("Column characteristic %d: %u\n", i + 1, characteristic);
            printf("Column shift %d: %d\n", i + 1, shift);
        }

        cyclic_shift_column(matrix[i], rows, shift);
    }
}

static int parse_dimension(const char *text) {
    char *end;
    errno = 0;

    long value = strtol(text, &end, 10);

    if (errno != 0 || end == text || *end != '\0' ||
        value <= 0 || value > INT_MAX) {
        print_error("Invalid matrix dimensions.");
    }

    return (int)value;
}

int main(int argc, char *argv[]) {
    if (argc < 3 || argc > 4) {
        print_error("Usage: matrix_transform rows cols [-m]");
    }

    int rows = parse_dimension(argv[1]);
    int cols = parse_dimension(argv[2]);

    int manual_input = 0;
    if (argc > 3 && strcmp(argv[3], "-m") == 0) {
        manual_input = 1;
    } else if (argc > 3) {
        print_error("Unsupported option.");
    }

    uint32_t **matrix = allocate_matrix(rows, cols);

    if (manual_input) {
        fill_matrix_manual(matrix, rows, cols);
    } else {
        fill_matrix_random(matrix, rows, cols);
    }

    printf("Original matrix:\n");
    print_matrix(matrix, rows, cols);

    transform_matrix(matrix, rows, cols);

    printf("Transformed matrix:\n");
    print_matrix(matrix, rows, cols);

    free_matrix(matrix, cols);
    return 0;
}
