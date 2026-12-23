class Solution(object):
    def maximumUnits(self, box, truck):
        box.sort(key = lambda a : a[1],reverse = True)
        units = 0

        for b,u in box:
            if truck == 0:
                break 
            b_taken = min(truck , b)
            units += (b_taken * u) 
            truck -= b_taken 
        return units



        
