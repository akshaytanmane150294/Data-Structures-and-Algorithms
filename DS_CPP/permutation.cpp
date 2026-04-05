



#include <iostream>
#include <vector>
#include <set>

using namespace std;

void solve(vector<int> &arr, int idx, vector<vector<int>> &ans){
    if (idx == arr.size()){
        ans.push_back(arr);
        return;
    }

    set<int> st;
    for(int i = idx; i < arr.size(); i ++){
        if (st.find(arr[i]) == st.end()){
            st.insert(arr[i]);
            swap(arr[i], arr[idx]);
            solve(arr, idx+1 , ans);
            swap(arr[i], arr[idx]);
        }
    }
}

vector<vector<int>> permutation(vector<int> &arr){
    vector<vector<int>> ans;
    solve(arr, 0 , ans);
    return ans;
}

int main(){
    vector<int> arr = {1, 2, 3};
    vector<vector<int>> result;
    result = permutation(arr);
    
    for (auto &row : result) {
    for (auto &val : row) {
        cout << val << " ";
    }
    cout << endl;
}
    // for(int i=0; i< ans.size(); i++){
    //     for(int j=0; j< ans[i].size(); j++){
    //         cout << ans[i][j] << " ";
    //     }
    //     cout << endl;
    // }
    return 0;
}