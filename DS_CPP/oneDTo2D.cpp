#include <iostream>
#include <vector>
using namespace std;

void display(const vector<int> &arr)
{
    cout << "1 D array:";
    for (int val : arr)
    {
        cout << val << "";
    }
    cout << endl;
}

int main()
{
    int n;
    cout << "Enter your number of element in 1d array:";
    cin >> n;
    if (n <= 0)
    {
        cout << "Invalid array size!" << endl;
        return 1;
    }
    vector<int> array1d(n);
    cout << "Enter your " << n << "Element" << endl;
    for (int i = 0; i < n; i++)
    {
        cin >> array1d[i];
    }
    display(array1d);

    return 0;
}