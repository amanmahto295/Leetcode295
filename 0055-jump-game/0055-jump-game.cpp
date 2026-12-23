class Solution {
public:
    bool canJump(vector<int>& nums) {
        int n = nums.size();
        int maxi=0;
        for(int i=0;i<n;i++){
            maxi=max(i+nums[i],maxi);
            if(maxi>=n-1){
                return true;
            }
            if(nums[i]==0 && i!=n-1){
                if(maxi<=i){

                    return false;
                }
            }
        }
        return true;
        
    }
};