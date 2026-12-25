class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        car_fleet = {}
        stack = []


        for i in range(len(speed)):
            car_fleet[position[i]] = speed[i]

        position.sort(reverse=True)


        for i in range(len(position)):
            time = (target - position[i]) / car_fleet.get(position[i])

            if not stack or time > stack[-1]:
                stack.append(time)

            else:
                continue
        
        return len(stack)






        

        


        