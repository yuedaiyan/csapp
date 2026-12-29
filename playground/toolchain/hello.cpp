#include <iostream>
#include <vector>

int main()
{
    std::vector<int> numbers{10, 20, 30};

    int sum = 0;

    for (int number : numbers) {
        sum += number;
    }

    std::cout << "Sum = " << sum << '\n';

    return 0;
}