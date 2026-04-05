#include <iostream>
using namespace std;

void swap(int &x, int &y){
    int temp = x;
    x = y;
    y = temp;
}

int main(){

    int x = 3, y = 7;
    // before swapiing
    cout << "value of x:"<< x << endl;
    cout << "value of y:"<< y << endl;

    // swaping
    cout << "After swapping" << endl;
    swap(x, y);
    
    // after swapiing
    cout << "value of x:"<< x << endl;
    cout << "value of y:"<< y << endl;

    return 0;
}
