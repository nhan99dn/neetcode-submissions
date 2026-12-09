class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p,s) for p,s in zip(position, speed)]
        pair.sort(reverse=True)
        st = []
        for pos, sp in pair:
            if not st:
                # add the current fleet to the top stack
                st.append((pos, sp))
                continue
            
            curHrTakes = float(target - pos) / sp
            curFleetHrTakes = float(target - st[-1][0]) / st[-1][1]
            # ignore if catch-up (part of the fleet when arrives target)
            # add new fleet to stack if can't
            if curHrTakes > curFleetHrTakes:
                st.append((pos, sp))
        return len(st)

