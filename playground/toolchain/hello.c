#include <stdio.h>

int main(void)
{
    int a = 10;
    int b = 20;
    int sum = a + b;

    printf("Hello, CSAPP!\n");
    printf("sum     = %d\n", sum);

    printf("char    = %zu bytes\n", sizeof(char));
    printf("int     = %zu bytes\n", sizeof(int));
    printf("long    = %zu bytes\n", sizeof(long));
    printf("pointer = %zu bytes\n", sizeof(void *));

    return 0;
}