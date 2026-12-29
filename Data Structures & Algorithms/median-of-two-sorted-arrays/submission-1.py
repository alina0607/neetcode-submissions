class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        if len(B) < len(A): A,B = B,A
        total = len(B) + len(A)
        half = total //2
        #for i in A
        l, r = 0, len(A)
        while l<=r:
            i = l + (r-l)//2
            #how many did you take for B
            j = half - i

            if i>0:
                Aleft = A[i-1]
            else:
                Aleft = float("-inf")
            
            if i < len(A):
                Aright = A[i]
            else:
                Aright = float("inf")
            

            if j>0:
                Bleft = B[j-1]
            else:
                Bleft = float("-inf")
            
            if j < len(B):
                Bright = B[j]
            else:
                Bright = float("inf")

            #cut right
            if Aleft <= Bright and Bleft <= Aright:
                if total%2 == 1:
                    return min(Aright,Bright)
                else:
                   return (max(Aleft,Bleft) + min(Aright,Bright))/2

            elif Aleft> Bright:
                r = i - 1
            else:
                l = i+1
