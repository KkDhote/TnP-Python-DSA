def buble_sort(arr):
    for i in range(len(arr)-1):
        for j in range(len(arr)-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
def selection_sort(arr):
    for i in range(len(l)-1):
        for j in range(i+1,len(l)):
            if arr[j]<arr[i]:
                arr[i],arr[j]=arr[j],arr[i]
def insertion_sort(l, n):
    for _ in range(n):
        a = int(input("Enter element: "))
        if len(l) == 0:
            l.append(a)
        elif a < l[0]:
            l.insert(0, a)
        elif a > l[-1]:
            l.append(a)
        else:
            for i in range(1, len(l)):
                if l[i-1] <= a <= l[i]:
                    l.insert(i, a)
                    break
def merge(arr, low, mid, high):
    temp = []
    l = low
    r = mid + 1
    while l <= mid and r <= high:
        if arr[l] < arr[r]:
            temp.append(arr[l])
            l += 1
        else:
            temp.append(arr[r])
            r += 1
    while l <= mid:
        temp.append(arr[l])
        l += 1
    while r <= high:
        temp.append(arr[r])
        r += 1
    for i in range(low, high + 1):
        arr[i] = temp[i - low]
def merge_sort(arr, low, high):
    if low >= high:
        return
    mid = (low + high) // 2
    merge_sort(arr, low, mid)    
    merge_sort(arr, mid + 1, high)   
    merge(arr, low, mid, high) 
def partition(arr,low,high):
    pivot=arr[low]
    i,j=low,high
    while i<j:
        while i<=high and arr[i]<=pivot:
            i+=1
        while j >= low and arr[j] > pivot:
            j-=1
        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[low], arr[j] = arr[j], arr[low]
    return j 
def quick_sort(arr,low,high):
    if low<high:
        pindex=partition(arr,low,high)
        quick_sort(arr,low,pindex-1)
        quick_sort(arr,pindex+1,high)
n=int(input("no of element:"))
l=list()
# insertion_sort(l,n)
# print(l)
# for i in range(n):
#     a=int(input("Enter element:"))
#     l.append(a)
# print("Pre:",l)
# buble_sort(l)
# print("Post",l)
# print("Pre:",l)
# selection_sort(l)
# print("Post",l)
# insertion_sort(l,n)
# print(l)