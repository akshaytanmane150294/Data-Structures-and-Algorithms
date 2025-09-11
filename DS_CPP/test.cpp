#include <iostream>
using namespace std;

int main()
{
    int a = 5;
    // int b = a++;
    int b = ++a;
    cout << "b = " << b << endl;
    cout << "a = " << a << endl;

    return 0;
}
