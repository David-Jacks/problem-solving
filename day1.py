#Array and hashing

# *** problem 1*****
# 1929. Concatenation of Array
# 
# def getConcatenation(self, nums: List[int]) -> List[int]:
#         # for 0 <= i < n
#         n = len(nums)
#         ans = [nums[x % n] for x in range(n*2)]

#         return ans

# ***problem 2***
# 217. Contains Duplicate
# 
# def containsDuplicate(self, nums: List[int]) -> bool:
        
#         # declare a dictionary use it to store the number of occurences of each element, 
#         # with the element and keys and the occurences as values.

#         ele_count = defaultdict(int)
#         n = len(nums)

#         for i in range(n):
#             ele_count[nums[i]] += 1
#             if ele_count[nums[i]] > 1:
#                 return True
            
#         return False

# *** problem 3***
# 242. Valid Anagram
# def isAnagram(self, s: str, t: str) -> bool:
    
        # # if t is an anagram of s return true
        # alpha_count = defaultdict(int)

        # for a in s:
        #     alpha_count[a] += 1 

        # for b in t:
        #     alpha_count[b] -= 1

        # for val in alpha_count.values():
        #     if val != 0:
        #         return False
        # return True
        
# *** problem 4***
# 242. Valid Anagram