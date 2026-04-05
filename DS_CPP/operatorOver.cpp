
#include <iostream>
using namespace std;
class Complex
{

private:
    int real;
    int img;

public:
    Complex(int r = 0, int i = 0)
    {
        real = r;
        img = i;
    }

    void display()
    {
        cout << real << " +i" << img << endl;
    }

    Complex operator+(Complex c)
    {
        Complex temp;
        temp.real = real + c.real;
        temp.img = img + c.img;
        return temp;
    }
    Complex operator-(Complex c)
    {
        Complex temp;
        temp.real = real - c.real;
        temp.img = img = c.img;
        return temp;
    }
};

int main()
{
    Complex c1(12, 13), c2(34, 26), c3, c4;
    c3 = c2 + c1;
    c4 = c2 - c1;

    c4.display();
    c3.display();
}