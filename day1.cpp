#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define vi vector<int> 
#define vvi vector<vector<int>>
#define vl vector<long long>
#define vvl vector<vector<long long>>

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL); cout.tie(NULL);

    vector<string> input;
    string line;

    while (getline(cin, line)) {
        input.push_back(line);
    }

    unordered_map<int, int> mp;
    for (auto& id: input) {
        ll num = stol(id);
        mp[num]++;
    }

    vector<pair<int, int>> vec;
    for (auto& [k, v]: mp) {
        vec.push_back({v, k});
    }

    sort(vec.begin(), vec.end());
    int k = 3;

    ll rst = 1;

    // part 1
    for (int i = vec.size() - 1; i >= 0 && k > 0; i--) {
        rst *= vec[i].second; k--;
    }

    rst = 1; 
    k = 3;
    // part 2
    for (int i = 0; i < vec.size() && k > 0; i++) {
        rst *= vec[i].second; k--;
    }

    cout << rst << endl;
    
    
    return 0;
}