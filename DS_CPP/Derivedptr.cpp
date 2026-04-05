

#include <iostream>
using namespace std;

class Base
{
public:
    Base()
    {
        cout << "Base class constructor" << endl;
    }
    void fun1()
    {
        cout << "This Base class Funtion1" << endl;
    }
};
class Derived : public Base
{
public:
    Derived()
    {
        cout << "Derived Class Constructor" << endl;
    }
    void fun2()
    {
        cout << "This Derived class Funtion-2" << endl;
    }
};

int main()
{
    Derived *a;
    // a = new Base();
    a->fun1();
    // ptr->fun2();  Compilation Error
    return 0;
}
