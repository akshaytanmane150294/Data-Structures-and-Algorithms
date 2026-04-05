
#include <iostream>
using namespace std;

class Base
{
public:
    Base()
    {
        cout << "Base class constructor :" << endl;
    }
    Base(int x)
    {
        cout << "Base class single parameter costructor :" << x << endl;
    }
};
class Derived : public Base
{
public:
    Derived()
    {
        cout << "Non-parameter Derived class";
    }
    Derived(int y)
    {
        cout << "Derived class Single parameter costructor :" << y << endl;
    }
    Derived(int x, int y) : Base(x)
    {
        cout << "Derived class Double parameter constructor :" << x << endl;
    }
};
int main()
{
    Derived d(2, 5);
    Derived c(10);
    return 0;
}
