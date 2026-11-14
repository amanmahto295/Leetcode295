class Solution {
public:
    int minimumSumSubarray(vector<int>& nums, int l, int r) {
        int n=nums.size();
        int mini= INT_MAX;
        for(int i=0;i<n;i++){
            int total=0;
            for(int j=i;j<n;j++){
                total+=nums[j];
                if(j-i+1>=l && j-i+1<=r){
                    if(total>0){
                        mini=min(mini,total);
                    }
                }
            }
        }
        if (mini!=INT_MAX){
            return mini;
        }
        return -1;
    }
};