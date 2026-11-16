class Solution {
public:
    string digitSum(string s, int k) {
        while(s.size()>k){
            int n=s.size();
            string a="";
            int total=0;
            for(int i=0;i<s.length();i++){
                total+=s[i]-'0';
                if ((i+1)%k==0){
                    a+=to_string(total);
                    total=0;
                }
                if(i==n-1 && (i+1)%k!=0){
                    a+=to_string(total);
                }


            }
            s=a;

        }
        return s;
        
    }
};