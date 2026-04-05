#include <iostream>
using namespace std;

int main()
{
    int n = 6;
    int sum = 0;
    bool isPrime = true;
    for (int i = 2; i * i <= n; i++)
    {
        if (n % i == 0)
        {
            isPrime = false;
            cout << "This is Non-prime number" << n << " ";
            break;
        }
    }
    if  (isPrime == true)
    {
        cout << "This is prime number:" << n;
    }
    else
    {
        cout << "This is Nonprime-number:" << n;
    }
    cout << endl;
    return 0;
}