

#include <iostream>
using namespace std;

class Rectangle
{
private:
    int length;
    int breath;

public:
    // UnParameterized Constructor
    Rectangle()
    {
        length = 1;
        breath = 1;
    }
    // Parameterized constructor
    Rectangle(int len, int bre)
    {
        length = len;
        breath = bre;
    }

    //  setter and getter
    int getlength()
    {
        return length;
    }

    int getbreath()
    {
        return breath;
    }

    void setlength(int l)
    {
        length = l;
    }
    void setbreath(int b)
    {
        breath = b;
    }

    // Function
    int area()
    {
        return length * breath;
    }
    int permieter()
    {
        return 2 * (length + breath);
    }
    //  Desctructor
    ~Rectangle()
    {
        cout << "Rectangle Destroyed";
    }
};

class Cuboid : public Rectangle
{
private:
    int height;

public:
    // Parameterized constructor
    Cuboid(int h)
    {
        height = h;
    }

    //  setter and getter
    int getheight(int h)
    {

        return height;
    }
    void setheight(int h)
    {
        height = h;
    }

    //  volume fuction
    int volume()
    {
        return getlength() * getbreath() * height;
    }
};
int main()
{
    Cuboid c(5);
    c.setlength(10);
    c.setbreath(7);
    cout << "Volume is " << c.volume() << endl;
}