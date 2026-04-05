#include <iostream>
using namespace std;

class Car
{
public:
    virtual void start()
    {
        cout << "Start car" << endl;
    }
    virtual void stop()
    {
        cout << " Stop car" << endl;
    }
};

class Innova : public Car
{
public:
    void start()
    {
        cout << " Start innova Car" << endl;
    }
    void stop()
    {
        cout << " Stop Innova Car" << endl;
    }
};

class Swift : public Car
{
public:
    void start()
    {
        cout << "Start swift car" << endl;
    }
    void stop()
    {
        cout << " Stop swift Car" << endl;
    }
};

int main()
{
    Car *ptr;

    ptr = new Innova();
    ptr->start();
    ptr->stop();
    delete ptr; // cleanup Innova

    ptr = new Swift();
    ptr->start();
    ptr->stop();
    delete ptr; // cleanup Swift

    return 0;
}
