



#include <iostream>
using namespace std;

bool accept(){
    
        cout << "Do you want to proceed or not \n";
        char answer = 0;
        cin >> answer;

        switch(answer){
            case 'y':
                return true;
            case 'n':
                return false;
            default:
            cout << "I'll take that for no \n";
            return false;
        }

   
}

int main(){
    bool res = accept();
    if(res){
        cout << "processing \n";
    }
    else{
        cout << "not processing \n";
    }
    return 0;
}