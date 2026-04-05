
#include <iostream>
using namespace std;


class Test{
    private:
    int a;
    int *p;

    public:
        Test(int x){
            a = x;
            p = new int[4];
            for(int i = 0; i < 4 ; i ++){
                p[i] = i+1;
            }
        }

        Test(const Test &t){
            a = t.a;
            p = new int[4];

            for(int i = 0; i < 4 ; i ++){
                p[i] = t.p[i];
            }

        }

        void getter(){
            cout << "a value: "<< a << endl;
            for(int i=0; i<4; i++){
                cout << p[i] << " ";
            }
            cout << endl;
        }

        ~Test(){
            delete[] p;
        }

};

int main(){
    Test m1(10);
    Test m2(m1);
    
    cout << "M1 ka integer"  << endl;
    m1.getter();
    
    cout << "M2 ka integer"  << endl;
    m2.getter();
    return 0;
}