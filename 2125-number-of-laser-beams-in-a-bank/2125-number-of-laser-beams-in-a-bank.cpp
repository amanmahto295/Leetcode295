class Solution {
public:
    int numberOfBeams(vector<string>& bank) {
        int n=bank.size();
        int m=bank[0].size();
        vector<int> arr;
        int count=0;
        for(int i=0;i<n;i++){
            count=0;
            for(int j=0;j<m;j++){
                if(bank[i][j]=='1'){
                    count++;
                }

            }
            if(count>0){
                arr.push_back(count);
            }
        }
        count=0;
        if(arr.size()<2) return 0;
        for(int i=0;i<arr.size()-1;i++){
            count=count+arr[i]*arr[i+1];
        }
        return count;
        
    }
};