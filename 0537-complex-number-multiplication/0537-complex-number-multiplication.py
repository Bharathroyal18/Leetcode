class Solution:
    def complexNumberMultiply(self, num1: str, num2: str) -> str:
        

        part1=num1.replace("i", "").split("+") #remove i and "1","1"
        part2=num2.replace("i", "").split("+") #remove i and "1","1"

        a=int(part1[0])
        b=int(part1[1])
        c=int(part2[0])
        d=int(part2[1])

        real=(a*c-b*d)
        imaginary=(a*d+b*c)

        result = str(real) + "+" + str(imaginary) + "i"

        return result