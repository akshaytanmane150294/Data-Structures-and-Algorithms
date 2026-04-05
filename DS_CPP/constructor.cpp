
#include <iostream>
using namespace std;

class Marker{
    private:
    string color;
    string nature;

    public:

    // Default construtor
    Marker(){
        color = "red";
        nature = "temporary";
    }

    // Parameterized constructor
    Marker(string color="red", string nature = "temporary"){
        this->color = color;
        this->nature = nature; 
    }

    // copy constructor
    Marker(Marker &m){
        this->color = m.color;
        this->nature = m.nature;
    }

    pair<string, string> getter(){
        return {color, nature};
    }

};

int main(){
    Marker m1("Blue", "Temporary");
    Marker m2("Black", "permanent");
    Marker m3(m2);

    cout << "first M1 color" << m1.getter().first << "first M1 nature" << m1.getter().second << endl;
    cout << "first M2 color" << m2.getter().first << "first M2 nature" << m2.getter().second << endl;
    cout << "first M3 color" << m3.getter().first << "first M3 nature" << m3.getter().second << endl;
    
    return 0;
}
