
#include <iostream>
using namespace std;

class Base
{
public:
    virtual void display()
    {
        cout << "Base class Display Fun" << endl;
    }
};

class Derived : public Base
{
public:
    void display()
    {
        cout << " Derived class fun: " << endl;
    }
};

int main()
{
    Base *ptr;
    ptr = new Derived();
    ptr->display();
    return 0;
}
