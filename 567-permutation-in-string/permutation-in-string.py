class Solution:
    def checkInclusion(self, p: str, s: str) -> bool:
        p_count=26*[0]
        window=26*[0]
        p_len=len(p)
        left=0
        right=0
        for i in range(p_len):
            p_count[ord(p[i])-ord('a')]+=1
        for right in range(len(s)): 
            window[ord(s[right])-ord('a')]+=1
            if p_len==right-left+1:
                if window==p_count:
                    return True
                window[ord(s[left])-ord('a')]-=1
                left+=1
            
        return False
        
                





        