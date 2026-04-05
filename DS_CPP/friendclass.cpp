

#include <iostream>
using namespace std;

class Base
{
private:
    int x;

protected:
    int y;

public:
    int z;
    friend class Derived;
};

class Derived
{

public:
    Base m;
    void show()
    {
        m.x = 19;
        m.y = 20;
        m.z = 30;
        cout << "Friend class x:" << m.x << endl;
        cout << "Friend class y:" << m.y << endl;
        cout << "Friend class z:" << m.z << endl;
    }
};

int main()
{
    Derived obj;
    obj.show();
    return 0;
}
