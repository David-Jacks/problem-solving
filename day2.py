# problem day 2

# *** 27. Remove Element***
# def removeElement(self, nums: List[int], val: int) -> int:
#         n = len(nums)
#         k, l = 0, n - 1

#         while k <= l:
#             if nums[k] == val:
#                 if nums[l] != val:
#                     nums[k], nums[l] = nums[l], nums[k]
#                     l -= 1
#                     k += 1
#                 else:
#                     l -= 1
#             else:
#                 k += 1
#         return k

# 169. Majority Element
#         n = len(nums)
#         k = n // 2
    
#         mydict = defaultdict(int)

#         for i in range(n):
#             mydict[nums[i]] += 1
#             if mydict[nums[i]] > k:
#                 return nums[i]