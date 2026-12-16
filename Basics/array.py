class solution:
    def sumOfArray(self, arr):
        total = 0
        for num in arr:
            total += num
        return total

    def countodd(self, arr):
        count = 0 
        for num in arr:
            if num % 2 ==1:
                count +=1
        return count 

    def largest(self, arr):
        max =0
        for num in arr:
            if max < num:
                max = num
        return max

    def linearsearch(self,n,target):
        for i in range(len(n)):
            if n[i] ==target:
                return i
        return -1

    def reverse(self,arr):
        left = 0 
        right = n-1
        while left > right:
            arr[left], arr[right] = arr[right], arr[left]
            left +=1
            right +=1
        return arr
    

n = list(map(int, input("Enter numbers separated by spaces: ").split()))
sol = solution()
print(sol.largest(n))
