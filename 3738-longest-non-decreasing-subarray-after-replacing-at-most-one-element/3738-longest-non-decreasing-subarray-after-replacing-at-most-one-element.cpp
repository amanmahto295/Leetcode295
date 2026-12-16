class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int n=nums.size();
        int prevSubLen=0;
        int result=1;
        int i=0;
        while(i<n){
            int j=i;
            while((j+1<n)&&(nums[j]<=nums[j+1])){
                j++;
            }
            //length +1 case
            int length=j-i+1;
            result=max(result,min(length+1,n));
            //case 2 merging
            if(i>=2){
                bool changeLeft=(nums[i-2]<=nums[i]);
                bool changeCurr=(i+1<n) && (nums[i-1]<=nums[i+1]);
                if(changeLeft||changeCurr){
                    result=max(result,prevSubLen+length);
                }
            }
            prevSubLen=length;
            i=j+1;
        }
        return result;

        
    }
};