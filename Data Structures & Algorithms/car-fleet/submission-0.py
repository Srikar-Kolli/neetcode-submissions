class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        map = {}
        stack = []


        for i in range(len(speed)):
            map[position[i]] = speed[i]

        position.sort(reverse=True)

        print(position)


        for i in range(len(position)):
            time = (target - position[i]) / map.get(position[i])

            if not stack:
                stack.append(time)

            else:
                if time <= stack[-1]:
                    continue
                else:
                    stack.append(time)
        

        return len(stack)






        

        


        