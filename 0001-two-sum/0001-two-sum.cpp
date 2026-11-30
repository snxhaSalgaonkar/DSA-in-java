

class Solution {
public:
    vector<int> twoSum(vector<int>& arr, int k) {
        unordered_map<int, int> map;
        int n = arr.size();

        for (int i = 0; i < n; i++) {
            int diff = k - arr[i];
            if (map.find(diff) != map.end()) {
                return {map[diff], i};  // Return the indices as a vector
            }
            map[arr[i]] = i;  // Store the current number and its index
        }
        
        return {};  // Return an empty vector if no solution is found
    }
};


