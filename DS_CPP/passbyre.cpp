
#include <iostream>
using namespace std;

void function(int &x, int &y){
   int temp = x;
   x = y;
   y = temp;
}

int main(){
    int x = 5, y = 7;
    cout <<"Before calling x and y : " << x << y << endl;
    function(x, y) ;
    cout << "After calling Function x: "<< x << y << endl;
    return 0;
}