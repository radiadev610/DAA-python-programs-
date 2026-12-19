def partition(arr,start,end):
    pindex=startpivot=arr[end]
    for i in range (start,end):
        if(arr[i]<=pivot):
            arr[i],arr[pindex]=arr[pindex],arr[i]
            pindex=pindex+1
    arr[pindex],arr[end]=arr[end],arr[pindex]
    return pindex
def quicksort (arr,start,end):
    if(start<end):
        pi=partition(arr,start,end)
        quicksort(arr,)