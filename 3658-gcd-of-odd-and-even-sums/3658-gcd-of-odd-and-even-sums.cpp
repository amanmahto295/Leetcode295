class Solution {
public:
    int gcdOfOddEvenSums(int n) {
        int count1=0;
        int count2=0;
        int i=1;
        int sum1=0;
        int sum2=0;
        while(count1<n && count2<n){
            if(i%2!=0){
                count1++;
                sum1=sum1+i;
                i++;
            }
            if(i%2==0){
                count2++;
                sum2=sum2+i;
                i++;
            }
        }
        int a=sum2;
        int b=sum1;
        int r=0;
        while(b>0){
            r=a%b;
            a=b;
            b=r;
        }
        return a;
        
    }
};