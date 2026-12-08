class Solution(object):
    def subsets(self, nums):
        result=[] # subsequences
        def generate(current, index):
            if index == len(nums):
                result.append(current.copy())
                return
            current.append(nums[index])
            generate(current, index+1)
            current.pop()
            generate(current,index+1)
        
        generate([],0)
        return result

        
        