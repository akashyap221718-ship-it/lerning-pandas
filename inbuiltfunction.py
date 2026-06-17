class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        Sortednums = nums1+nums2
        Sortednums.sort()
        if len(Sortednums)%2==0:
            i=len(Sortednums)/2
            return (Sortednums[i]+Sortednums[i-1])/2
        else:
            i = (len(Sortednums)-1)/2
            return i
obj = Solution()
ret = obj.findMedianSortedArrays([1,2,3],[4,5,6])
print(ret)

