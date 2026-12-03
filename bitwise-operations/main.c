#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <errno.h>
#include <time.h>
#include <ctype.h>

void print_binary(uint64_t num) {
    for (int i = 63; i >= 0; i--) {
        printf("%d", (int)((num >> i) & 1));

        if (i % 8 == 0 && i != 0) {
            printf(" ");
        }
    }
    printf("\n");
}

uint64_t reverse_bits(uint64_t num) {
    uint64_t reversed = 0;

    for (int i = 0; i < 64; i++) {
        reversed = (reversed << 1) | (num & 1);
        num >>= 1;
    }

    return reversed;
}

int main(int argc, char *argv[]) {
    uint64_t num;
    char *endptr;

    if (argc > 2) {
        fprintf(stderr, "Usage: %s [number]\n", argv[0]);
        return EXIT_FAILURE;
    }

    if (argc == 2) {
        errno = 0;
        unsigned long long value = strtoull(argv[1], &endptr, 10);

        if (!isdigit((unsigned char)argv[1][0]) ||
            endptr == argv[1] ||
            *endptr != '\0' ||
            errno != 0 ||
            value > UINT64_MAX) {
            fprintf(stderr, "Error: '%s' is not a valid unsigned 64-bit number.\n",
                    argv[1]);
            return EXIT_FAILURE;
        }

        num = (uint64_t)value;
    } else {
        srand((unsigned int)time(NULL));
        num = 0;

        for (int i = 0; i < 64; i++) {
            num = (num << 1) | (uint64_t)(rand() % 2);
        }
    }

    printf("Original number in binary:\n");
    print_binary(num);

    printf("Number after bit reversal in binary:\n");
    print_binary(reverse_bits(num));

    return EXIT_SUCCESS;
}
