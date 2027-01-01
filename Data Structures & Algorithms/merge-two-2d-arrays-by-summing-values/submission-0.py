class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        result = []
        array1pointer, array2pointer = 0, 0
        while array1pointer < len(nums1) and array2pointer< len(nums2):
            if nums1[array1pointer][0] <  nums2[array2pointer][0]:
                result.append(nums1[array1pointer])
                array1pointer += 1
            elif nums1[array1pointer][0] >  nums2[array2pointer][0]:
                result.append(nums2[array2pointer])
                array2pointer += 1
            else:
                result.append([nums1[array1pointer][0], nums1[array1pointer][1] + nums2 [array2pointer][1]])
                array1pointer+=1
                array2pointer+=1
        
        if array1pointer == len(nums1):
            result.extend(nums2[array2pointer:])
        else:
            result.extend(nums1[array1pointer:])
        
        return result

        
