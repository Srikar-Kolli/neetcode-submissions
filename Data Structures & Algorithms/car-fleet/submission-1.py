class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        car_fleet = {}
        stack = []


        for i in range(len(speed)):
            car_fleet[position[i]] = speed[i]

        position.sort(reverse=True)


        for i in range(len(position)):
            time = (target - position[i]) / car_fleet.get(position[i])

            if not stack:
                stack.append(time)

            else:
                if time <= stack[-1]:
                    continue
                else:
                    stack.append(time)
        

        return len(stack)






        

        


        