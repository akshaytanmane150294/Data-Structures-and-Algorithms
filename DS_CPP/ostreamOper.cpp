

#include <iostream>
using namespace std;

class Complex
{
private:
    int real;
    int img;

public:
    Complex(int r, int c)
    {
        real = r;
        img = c;
    }
    friend ostream &operator<<(ostream &o, Complex &c);
};

ostream &operator<<(ostream &out, Complex &c)
{
    out << c.real << "+i" << c.img << endl;
    return out;
}

int main()
{
    Complex c1(4, 6);
    cout << c1;
    operator<<(cout, c1);
    return 0;
}
