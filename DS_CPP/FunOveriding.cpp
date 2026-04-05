

#include <iostream>
using namespace std;

class Base
{
public:
    Base()
    {
        cout << "Base class Constructor:" << endl;
    }
    void display()
    {
        cout << "Base class display fun" << endl;
    }
};

class Derived : public Base
{
public:
    // Derived() : Base()
    // {
    //     cout << "Derived class Constructor" << endl;
    // }
    void display()
    {
        cout << "Derived class display fun" << endl;
    }
};

int main()
{
    Derived d;
    // Base *ptr = new Derived();
    // ptr->display();
    d.display();
    return 0;
}
