
#include <iostream>
using namespace std;

class Emp
{
private:
    int id;
    string name;

public:
    Emp()
    {
        cout << "Non-parameter Constructor: " << endl;
    }
    Emp(int eid, string n)
    {
        id = eid;
        name = n;
    }

    int getid()
    {
        return id;
    }

    string getName()
    {
        return name;
    }
};

class FulltimeEmp : public Emp
{
private:
    int sal;

public:
    FulltimeEmp(int eid, string n, int w) : Emp(eid, n)
    {
        sal = w;
    }

    int getSal()
    {
        return sal;
    }
};

class PartimeEmp : public Emp
{
private:
    int wage;

public:
    PartimeEmp(int eid, string n, int w) : Emp(eid, n)
    {
        wage = w;
    }
    int getwage()
    {
        return wage;
    }
};

int main()
{
    PartimeEmp a(1, "Raj", 1000);
    FulltimeEmp b(2, "Piku", 2000);
    cout << "Name of Employee: " << a.getName() << " And Their Wage: " << a.getwage() << endl;
    cout << "Name of Employee: " << b.getName() << " And Their Salary: " << b.getSal() << endl;
    return 0;
}