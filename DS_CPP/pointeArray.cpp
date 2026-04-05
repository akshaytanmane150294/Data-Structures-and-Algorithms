

#include <iostream>
using namespace std;
void passArray(int arr[], int n)
{
    int i = 0;
    int j = n - 1;
    int temp;
    while (i < j)
    {
        temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
        i++;
        j--;
    }

    for (int i = 0; i < n; i++)
    {
        cout << arr[i] << ' ';
    }
    cout << endl;
}
int main()
{
    int arr[5] = {1, 2, 3, 4, 5};
    int n = sizeof(arr) / sizeof(arr[0]);
    int res;
    passArray(arr, n);

    return 0;
}