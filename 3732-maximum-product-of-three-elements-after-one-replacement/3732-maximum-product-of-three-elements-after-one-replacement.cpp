class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        int n=nums.size();
        vector<int> arr;
        for(int i=0;i<n;i++){
            arr.push_back(abs(nums[i]));

        }
        sort(arr.begin(),arr.end());
        long long prod=1LL*arr[n-1]*arr[n-2]*pow(10,5);
        return prod;
        
    }
    
};