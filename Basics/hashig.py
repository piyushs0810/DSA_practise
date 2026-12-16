class solution:
    def Countfreq(self,arr):
        freq= {}
        for n in arr:
            freq[n] = freq.get(n,0) +1
        return [[key,value] for key,value in freq.items()]

n = list(map(int, input('enter anny array:').split()))
sol = solution()
print(sol.Countfreq(n))