
#include <iostream>
using namespace std;

class Marker
{
private:
    string color;
    string nature;

public:
    // Defualt constructor
    Marker()
    {
        color = "Red";
        nature = "Temp";
    }
    Marker(string color = "Green", string nature = "perma")
    {
        this->color = color;
        this->nature = nature;
    }
    Marker(Marker &m)
    {
        this->color = m.color;
        this->nature = m.nature;
    }

    pair<string, string> getter()
    {
        return {color, nature};
    }
};
int main()
{
    Marker m1("Blue", "Permanent");
    Marker m2("Red", "extra");

    Marker m3(m1);
    cout << "This is first m1: Color" << m1.getter().first << "This is first m1: Nature" << m1.getter().second << endl;
    cout << "This is first m1: Color" << m2.getter().first << "This is first m2: Nature" << m2.getter().second << endl;
    cout << "This is first m1: Color" << m3.getter().first << "This is first m2: Nature" << m3.getter().second << endl;
    return 0;
}
