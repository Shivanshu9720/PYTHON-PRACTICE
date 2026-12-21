## MIT LEC 23:
## LINEAR SEARCHING :





#-----------------------------------------------------------------------------------------

## 📌BISECTION SEARCHING : "LIST SHOULD BE SORTED 💡"
## STANDARD BINARY SEARCH :



##📌 FIRST WAY : USING SLICING " on each call pass copy of list"
## COST : O(log(n)*n) --> n is len(list)
## RECURSION TAKE O(log(n)) AND PASSING COPY OF LIST IN CLL TAKE O(n)


def BS (L,e):
    if L == []:
        return False  # base case : 
    elif len(L) == 1:
        return L[0] == e


    else:
        half = len(L)//2 # int division (GIVE INDEX:)
        if L[half] >e:
            return BS(L[:half],e) # pass a copy of half list each time (left side of list)
        else:
            return BS(L[half:],e)  # pass a copy of half list each time (right side of list)

my_list = [2, 5, 8, 12, 16, 23, 38]

# ONLY PASS LIST AND TARGET :
print(BS(my_list, 23))   # Output: True
print(BS(my_list, 10))   # Output: False    

#------------------------------------------------------------------------------------------------

## 📌WAY 2: OPTIMIZED ::  COST : O(log(n))::  VERY FAST :
## here we use start and end pointer instant of passing copy of half list on each call :

def BS(L,e):
    def BS_helper(L,e,start,end): ## 💡 start and end can assume as lower and higher value :

        if start == end :   # base case (single element left in list)
            return L[end] == e # WE WRITE BASE CASE ALWAYS INSIDE RECURSIVE FNS SO THAT IT CAN RETURN THE RESULT AT THE END 
        
# -------------------------

        mid = (start+end)//2 # mid index
        if L[mid] == e:
            return True 


        elif L[mid] > e:
            if start == mid : # nothing left to search 
                return False
            else:
                return BS_helper(L,e,start,mid-1) # [NEED TO GRAB LEFT SIDE] :taking left side of element and one element less from mid : in each call 
                                                  ## srink the list from right side by (mid-1) as end index

        else:
            return BS_helper(L,e,mid+1,end) ## [GRAB RIGHT SIDE] : taking start as (mid+1) index and end is end index :

# ---------------------------------

    if len(L) == 0:  ##🚨 IT PROVIDE THE INITIALL LOW AND HIGH INDEX WHEN LENGTH OF LIST >= 1:
            return False # IF HAS 0 ELEMENT :
    else:
            return BS_helper(L,e,0,len(L)-1) # IF HAS MORE THEN equal to ONE ELEMENT : start index = 0 , end index = len(l)-1 

        

# ONLY PASS LIST AND TARGET :
print(BS(my_list, 23))   # Output: True
print(BS(my_list, 10))   # Output: False    

