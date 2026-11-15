class Solution {
public:
    int numOfSubarrays(vector<int>& arr) {
        int n=arr.size();
        long long count=0;
        long long total=0;
        long long odd_count=0;
        long long even_count=1;
        for(int i=0;i<n;i++){
            total+=arr[i];
            if(total%2!=0){
                count+=even_count;
                odd_count+=1;
            }
            else{
                count+=odd_count;
                even_count+=1;
            }

        }
        return count%(1000000007);
        
    }
};