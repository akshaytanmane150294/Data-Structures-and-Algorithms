

#include <iostream>
using namespace std;

// int main()
// {
//     int arr[6] = {1, 2, 3, 4, 5, 6};
//     int size = sizeof(arr) / sizeof(arr[0]);
//     for (int i = 0; i < size; i++)
//     {
//         cout << arr[i] << endl;
//     }
//     return 0;
// }

// int main()
// {
//     int arr[] = {1, 2, 3, 4, 5};
//     cout << arr[3] << endl;
//     return 0;
// }

// int main()
// {
//     char arr[] = {'a', 'b', 'c', 'd'};
//     cout << "Size of arr[0]:" << sizeof(arr[0]) << endl;
//     cout << "Size of arr[0]:" << sizeof(arr) << endl;
//     int n = sizeof(arr) / sizeof(arr[0]);
//     cout << n << endl;
//     return 0;
// }

int main()
{
    int arr[5];

    cout << arr << endl;
    cout << &arr[0] << endl;
    return 0;
}