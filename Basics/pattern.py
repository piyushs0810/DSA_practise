class Solution:
    def pattern1(self, n):
        for i in range(n):
            print("*" * n)

    def pattern2(self, n):
        for i in range(n):
            print("*" * (i + 1))

    def pattern3(self, n):
        for i in range(n):
            print(i * " " + "*" * (n - i))

    def pattern4(self, n):
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    def pattern5(self, n):
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(i, end=" ")
            print()

    def pattern6(self, n):
        for i in range(n):
            spaces = " " * (n - i - 1)
            stars = "*" * (2 * i + 1)
            print(spaces + stars)

    def pattern7(self, n):
        for i in range(n):
            spaces = " " * (n - i - 1)
            stars = "*" * (2 * i + 1)
            print(spaces + stars)
        for i in range(n - 2, -1, -1):
            spaces = " " * (n - i - 1)
            stars = "*" * (2 * i + 1)
            print(spaces + stars)

    def pattern8(self, n):
        for i in range(n):
            print("*" * (i + 1))
        for i in range(n - 1, -1, -1):
            print("*" * (i + 1))

    def pattern9(self, n):
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                if (i + j) % 2 == 0:
                    print("1", end=" ")
                else:
                    print("0", end=" ")
            print()

    def pattern10(self, n):
        a = 1
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(a, end=" ")
                a += 1
            print()


n=int(input("Enter the number of rows: "))
sol=Solution()
sol.pattern10(n)
