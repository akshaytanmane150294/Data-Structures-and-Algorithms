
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
        cout << real << "+i" << img << endl;
    }

    Complex add(Complex c)
    {
        Complex temp;
        temp.real = real + c.real;
        temp.real = img + c.img;
        return temp;
    }
};

int main()
{
    Complex c1(5, 6), c2(15, 16), c3;
    c3 = c1.add(c2);
    c3.display();
}