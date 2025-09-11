#include <iostream>
#include <climits>
using namespace std;

int main()
{
    int arr[7] = {12, 10, 7, 22, -14, 6, 8};
    int size = 7;
    int smallest = INT_MAX;

    for (int i = 0; i < size; i++)
    {
        if (arr[i] < smallest)
        {
            smallest = arr[i];
        }
    }

    cout << "Smallest Value = " << smallest << endl;
    return 0;
}
