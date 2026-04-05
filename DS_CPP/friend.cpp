
#include <iostream>
using namespace std;

class Base
{
private:
    int x;

protected:
    int y;

public:
    Base()
    {
        x = 50;
        y = 66;
    }

    friend void fun(Base b);
};

void fun(Base b)
{
    cout << "Friend fun called " << b.x << endl;
    cout << "Friend fun called " << b.y << endl;
};

int main()
{
    Base b;
    fun(b);
}
