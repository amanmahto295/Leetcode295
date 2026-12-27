class Solution {
public:
    int jump(vector<int>& nums) {
        int n=nums.size();
        int jump=0, farthest=0, left=0, right=0;
        while(right<n-1){
            farthest=0;
            for(int i=left;i<(right+1);i++){
                farthest=max(farthest,i+nums[i]);

            }
            jump++;
            left=right+1;
            right=farthest;
        }
        return jump;
        
    }
};