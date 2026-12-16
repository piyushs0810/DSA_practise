class solution:
    def digCounting(self, n):
        if n == 0:
            return 1
        count = 0
        while n > 0:
            n //= 10
            count += 1
        return count

    def sumOfDigits(self, n):
        if n == 0:
            return 0
        sum = 0
        while n > 0:
            sum += n % 10
            n //= 10
        return sum

    def factorial(self, n): 
        if n == 0 or n == 1:
            return 1
        else:
            return n * self.factorial(n - 1)

    def reverseNumber(self, n):
        reversed_num = 0
        while n > 0:
            digit = n % 10
            reversed_num = reversed_num * 10 + digit
            n //= 10
        return reversed_num

    def primenumber(self, n):
        if n <= 1:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

    def divisors(self, n):
        divisors = []
        for i in range(1, n + 1):
            if n % i == 0:
                divisors.append(i)
        return divisors

n = int(input("Enter a number: "))
sol = solution()
print(sol.digCounting(n))
print(sol.sumOfDigits(n))
print(sol.reverseNumber(n))
print(sol.factorial(n))
print(sol.primenumber(n))