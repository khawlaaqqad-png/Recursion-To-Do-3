#Recursive Binary Search
def binary_search(arr, val, start= 0, end=None):
#we give the end the lash value
    if end is None:
        end = len(arr) - 1
#Base Case (when start > end then the val not found)
    if start > end:
        return False
    mid = (start + end) // 2

#Forward Progress
    if arr[mid] == val:
        return True
    elif val < arr[mid]:
        return binary_search(arr, val, start, mid - 1)
    elif val > arr[mid]:
        return binary_search(arr, val, mid + 1, end)

print(binary_search([1, 2, 3, 8, 4, 9, 5], 9))
print(binary_search([1, 2, 3, 8, 4, 9, 5], 4))

#Greatest Common Factor
def Greatest_Common_Factor(a, b):
    #Base Case
    if a == b:
        return a

    #Forward Progress
    if a > b:
        return Greatest_Common_Factor(a - b,b)
    else:
        return Greatest_Common_Factor(a, b - a)

print(Greatest_Common_Factor(12 ,8))
print(Greatest_Common_Factor(8, 88))

#Tarai
def Tarai(x ,y ,z):
    #Base Case
    if x <= y:
        return y

    #Forward Progress
    return Tarai(
        Tarai(x - 1, y, z),Tarai(y - 1, z, x),Tarai(z - 1, x, y)
    )
print(Tarai(10, 2, 9))
print(Tarai(5, 6, 4))

#String: In-Order Subsets
def str_Subsets(s):
    #Base Case (move to the end "")
    if s == "":
        return [""]

    #Forward Progress
    result = str_Subsets(s[1:]) #[1:] move in index to the end and go back
    new_arr = []
    for item in result:
        new_arr.append(item)
        new_arr.append(s[0] + item)
    return new_arr

print(str_Subsets("abc"))