#include <iostream>
using namespace std;

class Shape
{
public:
    virtual float area() = 0;
    virtual float perimeter() = 0;
};

class Rectangle : public Shape
{
private:
    float length;
    float breadth;

public:
    Rectangle(int l, int b)
    {
        length = l;
        breadth = b;
    }

    float area()
    {
        return length * breadth;
    }
    float perimeter()
    {
        return 2 * (length + breadth);
    }
};

class Circle : public Shape
{
private:
    float radius;

public:
    Circle(int r)
    {
        radius = r;
    }

    float area()
    {
        return 3.14 * (radius * radius);
    }
    float perimeter()
    {
        return 2 * 3.14 * radius;
    }
};

int main()
{
    Shape *s = new Rectangle(10, 5);
    cout << "Area of Rectangle : " << s->area() << endl;
    cout << "Perimeter of Rectangle : " << s->perimeter() << endl;
    delete s;
    Shape *d = new Circle(5);
    cout << "Area of circle : " << d->area() << endl;
    cout << "Perimeter of circle : " << d->perimeter() << endl;
    delete d;
    return 0;
}