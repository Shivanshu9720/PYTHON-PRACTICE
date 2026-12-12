# # CLASSICAL VERSION FOR FIXED SIZE WINDOW 📌
# # FOR MAX OF ELEMENTS 🚨
# # IN THIS WE SLIDE THE WINDOW OVER ARRAY AND ADD ALL ELEMENT EQUAL TO WINDOW SIZE 
# # EX: [1,2,3,4,5] AND SIZE OF SUBARRY IS K = 3
# # FIRST WINDOW [1,2,3] SECOND > [2,3,4] > [3,4,5] HERE WE WHEN EVER SLIDE THE WINDOW WE APPEND ALL 3 ELEMENT IN SUBARRY
# # SO OPERATION ON EVERY WINDOW IS EQUAL TO SIZE K , SO TC IS - O(K)
# # NUMBER OF SLIDEWINDOW IS (N-K) , TC IS - O(N-K)
# # FOR CLASSICAL LOOP OR NO OF SLIDE WINDOW IS (N-K+1)SEE THE ABOVE EXMAPLE 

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
#     for i in range(len(nums)-k): # HERE WE NOT ADD +1 BECAUSE WHEN THE LAST WINDOW n-k+1 > i = 5-3+1 = 3
#                                  # AT i = 3 nums[i+k] = nums[6] not exit❌
#         current_sum -= nums[i]
#         current_sum += nums[i+k]
#         if current_sum > max_sum:
#             max_sum = current_sum
#     return max_sum

#  print(max_subarray_sum_size([4,2,1,-9,8,4,3],3))


