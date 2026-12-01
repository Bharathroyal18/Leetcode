
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:

        stack = []
        for current in asteroids:

            while stack and stack[-1] > 0 > current:       #stack>0>current 

                if abs(current) > stack[-1]:
                    stack.pop()
                elif abs(current) == stack[-1]:
                    stack.pop()
                    break

                else:
                    break

            else:
                stack.append(current)

        return stack
