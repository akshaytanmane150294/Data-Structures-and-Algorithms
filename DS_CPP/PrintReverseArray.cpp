

#include <iostream>
using namespace std;

int main()
{
    int x = 10;
    int *myptr;

    myptr = &x;
    cout << " Value of x is : ";
    cout << x << endl;

    cout << "Print addres store in myptr";
    cout << myptr << endl;

    cout << "Print value store in *myptr";
    cout << *myptr << endl;

    return 0;
}