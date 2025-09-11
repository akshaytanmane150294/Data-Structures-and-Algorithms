#include <iostream>
using namespace std;

// int main()
// {
//     int n = 3;
//     for (int i = 1; i <= n; i++)
//     {
//         char ch = 'A';
//         for (int j = 1; j <= n; j++)
//         {
//             cout << ch << " ";
//             ch = ch + 1;
//         }
//         cout << endl;
//     }
//     cout << endl;
//     return 0;
// }

// int main()
// {
//     int n = 3;
//     int num = 1;
//     for (int i = 0; i < n; i++)
//     {
//         for (int j = 0; j < n; j++)
//         {
//             cout << num << " ";
//             num += 1;
//         }
//         cout << endl;
//     }
//     cout << endl;
//     return 0;
// }

// Outer line kitne line
// int main()
// {
//     int n = 5;
//     for (int i = 0; i < n; i++)
//     {
//         for (int j = 0; j < i + 1; j++)
//         {
//             cout << i + 1;
//         }
//         cout << endl;
//     }
//     cout << endl;
//     return 0;
// }

int main()
{
    int n = 5;
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < i + 1; j++)
        {
            cout << j;
        }
        cout << endl;
    }
    cout << endl;
    return 0;
}
