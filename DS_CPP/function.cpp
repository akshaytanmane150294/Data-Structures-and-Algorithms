


#include <iostream>
using namespace std;

void function1(){
    cout << "only display this" << endl;
}
int function2(int a, int b){
    int res;
    res = a + b;
    return res;
}
int main(){
    function1();
    int res = function2(4, 5);
    cout << "This is Functions 2:" << res << endl;
    return 0;
}