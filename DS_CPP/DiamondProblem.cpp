
#include <iostream>
using namespace std;

class Grand
{
public:
    Grand()
    {
        cout << "---> Non-parameter grand Constructor:" << endl;
    }
    Grand(int x)
    {
        cout << "---> grand Constructor:" << x << endl;
    }
};
class Father : virtual public Grand
{
public:
    Father(int x) : Grand(x)
    {
        cout << "^---Father Constructor:" << x << endl;
    }
};

class Mother : virtual public Grand
{
public:
    Mother(int x) : Grand(x)
    {
        cout << "^---Mother Constructor:" << x << endl;
    }
};

class Child : public Father, public Mother
{
public:
    Child(int y) : Mother(y), Father(y)
    {
        cout << "^---Child class Constructor: " << y << endl;
    }
};

int main()
{
    Child d(4);
    return 0;
}