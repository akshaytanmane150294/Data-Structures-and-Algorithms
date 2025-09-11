

#include <iostream>
using namespace std;

int main()
{
    int n = 10;
    for (int i = 1; i <= n; i++) // Kitne - Line
    {

        for (int j = 1; j <= i; j += 1) // Line ke ander Kya kam
        {
            cout << "*";
        }
        cout << endl;
    }
    cout << endl;
    return 0;
}