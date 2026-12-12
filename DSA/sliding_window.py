# # CLASSICAL VERSION FOR FIXED SIZE WINDOW 📌
# # FOR MAX SUM OF ELEMENTS 🚨
# # IN THIS WE SLIDE THE WINDOW OVER ARRAY AND ADD ALL ELEMENT EQUAL TO WINDOW SIZE 
# # EX: [1,2,3,4,5] AND SIZE OF SUBARRY IS K = 3
# # FIRST WINDOW [1,2,3] SECOND > [2,3,4] > [3,4,5] HERE WE WHEN EVER SLIDE THE WINDOW WE APPEND ALL 3 ELEMENT IN SUBARRY
# # SO OPERATION ON EVERY WINDOW IS EQUAL TO SIZE K , SO TC IS - O(K)
# # NUMBER OF SLIDEWINDOW IS (N-K) , TC IS - O(N-K)
# # FOR CLASSICAL, ! LOOP OR NO OF SLIDE WINDOW IS (N-K+1)SEE THE ABOVE EXMAPLE 

# def max_subarray_sum_size(nums,k):
#     max_sum = 0 # initially anything can taken
#     for i in range(len(nums)-k+1): # i = 0,1,2.. NO OF WINDOW ! AND IN RANGE STOP IS NOT INCLUDED 
#         current_sum = sum(nums[i:i+k]) # SLICING / i+k IS NOT INCLUDED 
#         if current_sum > max_sum:
#             max_sum = current_sum
#     return max_sum

# print(max_subarray_sum_size([4,2,1,-9,8,4,3],3)
# )

# print(sum([1,2,3,4]))

# #📌VERSION 2 OPTIMISE WAY 
# # HERE WE INSTANT OF ADDING ALL ELEMENT IN SUBARRY EVERY TIME WHEN IT SLIDE WE JUST
# # SUBTRACT FIRST ELEMENT AND ADD NEXT ELEMENT 
# # EX: # EX: [1,2,3,4,5] AND SIZE OF SUBARRY IS K = 3 NOTE : IN RANGE OR  SCLICING STOP IS NOT INLUDE
# # CURRENT SUM = SUM(NUMS[:3]) = 6
# # NOW INSTANT OF MAKING NEW WINDOW AND ADDING IN 2,3,4 WE JUST DO ..> CURRENT SUM -1+4 SAME THING 😊 = 6-1+4 = 9

# def max_subarray_sum_size(nums,k):
#     current_sum = sum(nums[:k])
#     max_sum = current_sum
#     for i in range(len(nums)-k): # FOR SLIDING THE WINDOW OVER ARRAY
#                                  # HERE WE NOT ADD +1 BECAUSE WHEN THE LAST WINDOW n-k+1 > i = 5-3+1 = 3
#                                  # AT i = 3 nums[i+k] = nums[6] not exit❌
#         current_sum -= nums[i]
#         current_sum += nums[i+k]
#         if current_sum > max_sum:
#             max_sum = current_sum
#     return max_sum

#  print(max_subarray_sum_size([4,2,1,-9,8,4,3],3))

# # 🚨FOR MAX PRODUCT :
# # CLASSICAL WAY JUST APPEND K ELEMENT IN SUBARRY EACH TIME AND SLIDE IT OVER ARRY TAKE O(nk) TC 
# # OPTIMIZED VERSION :
# # EX : [1,2,3,4,5] FOR K = 3 !! FIST WE FIND CURRENT SUM OF SUBARRAY [1,2,3]
# # THEN FOR SLIDE THE WINDOW, WE JUST REMOVE 1 AND MULTIPLY 4 ,TO DO THIS JUST DIVIDE FIRST ELEMENT AND MULTIPLY BY NEXT ELEMENT 
# #📌TC IS O(n) AND SC IS O(1)


# def max_subarray_product_size_k(nums,k):
#     current_product = 1
#     for i in range(k):  #  TO GET THE PRODUCT OF FIST WINDOW EX: [1,2,3] FOR K = 3
#         current_product*=nums[i]
#     max_product = current_product
#     for i in range(len(nums)-k): # FOR SLIDE THE WINDOW 
#         current_product /= nums[i]
#         current_product *= nums[i+k]
#         max_product = max(current_product,max_product)

#     return max_product

# print( max_subarray_product_size_k([4,2,1,-9,8,2,3],3))

# # QUESTION 1 :🎯
# # GIVEN A THREE ARGUMENT A ARRAY OF NUMBERS AND TARGET SUM AND SIZE OF WINDOW 
# # HOW MANY OF SUBARRAY OF SIZE K SUM UP TO TARGET SUM 
# def subarray_size_target(nums,target,k):
#     count = 0
#     current_sum = sum(nums[:k])
#     count = 1 if current_sum == target else 0
       
#     for i in range(len(nums)-k):
#         current_sum -= nums[i]
#         current_sum += nums[i+k]
#         if current_sum == target:
#             count+=1
#     return count

# print(subarray_size_target([2,3,2,2,3,1,3,8,5,0,2,4],7,3))



## QUESTION 2 :
# #HAS SUBSTRING ANAGRAM PROBLEM 
# #GIVEN STRING IS ' greyhounds' and TARGET ANAGRAM IS 'hoy' 
## DOES 'hoy' IS IN STRING ANS IS YES IT IS IT CAN BE IN ANY ORDER SEEN 'yho'
# # FOR 'gruyheonds' TARGET IS 'hoy' ANS IS NO ! BECAUSE IT SHOULD BE IN CONTINUOUS ..

# # HERE WE USE SET BECAUSE IT HAS O(1) FOR ADDING AND REMOVAL OF ELEMENT AND ALSO UNORDERD 
# # AND WE CAN DO COMPAIR TWO SET USING' ==' IT CHECK WHETHER THE ELEMENTS OF BOTH SET ARE SAME OR NOT, NO MATTER OF THEIR ORDER 
## OVERALL TC IS : O(nk)



# def has_substring_anagram(s,anagram):
#     k = len(anagram) # anagram length is window length
#     window_set = set(s[:k]) # grab/ slice the first three element and convert in set 
#     anagram_set = set(anagram)
#     # print(anagram_set) #>> to see how it looks
#     # ALWAYS CHECK FIRST WINDOW 
#     if window_set == anagram_set:
#         return True 
#     for i in range(len(s)-k):  TC IS : O(n)
#         window_set.remove(s[i])
#         window_set.add(s[i+k])
#         if window_set == anagram_set: TC IS THIS OPERATION IS : O(k)
#            return True
#     return False

# print(has_substring_anagram('greyhound', 'hoy'))





# VARIABLE SLIDE WINDOW:
