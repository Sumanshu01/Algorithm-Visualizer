def bubble_sort(arr):
    steps = []
    n = len(arr)
    # Record initial state
    steps.append({
        "step": 0,
        "action": "initial",
        "indices": [],
        "array": list(arr),
        "explanation": f"Starting array with {n} elements."
    })
    
    step_count = 1
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            steps.append({
                "step": step_count,
                "action": "compare",
                "indices": [j, j+1],
                "array": list(arr),
                "explanation": f"Comparing element {arr[j]} and {arr[j+1]}."
            })
            step_count += 1
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                steps.append({
                    "step": step_count,
                    "action": "swap",
                    "indices": [j, j+1],
                    "array": list(arr),
                    "explanation": f"Swapping because {arr[j+1]} is greater than {arr[j]}."
                })
                step_count += 1
                
        steps.append({
            "step": step_count,
            "action": "sorted",
            "indices": [n - i - 1],
            "array": list(arr),
            "explanation": f"Element {arr[n-i-1]} is in its sorted position."
        })
        step_count += 1
        
        if not swapped:
            steps.append({
                "step": step_count,
                "action": "complete",
                "indices": list(range(n-i-1)),
                "array": list(arr),
                "explanation": "No swaps occurred. Array is fully sorted."
            })
            break
            
    return steps

def selection_sort(arr):
    steps = []
    n = len(arr)
    step_count = 1
    
    steps.append({
        "step": 0,
        "action": "initial",
        "indices": [],
        "array": list(arr),
        "explanation": "Starting Selection Sort."
    })
    
    for i in range(n):
        min_idx = i
        steps.append({
            "step": step_count,
            "action": "highlight",
            "indices": [min_idx],
            "array": list(arr),
            "explanation": f"Assuming {arr[min_idx]} is the minimum element."
        })
        step_count += 1
        
        for j in range(i+1, n):
            steps.append({
                "step": step_count,
                "action": "compare",
                "indices": [min_idx, j],
                "array": list(arr),
                "explanation": f"Comparing minimum {arr[min_idx]} with {arr[j]}."
            })
            step_count += 1
            
            if arr[min_idx] > arr[j]:
                min_idx = j
                steps.append({
                    "step": step_count,
                    "action": "new_min",
                    "indices": [min_idx],
                    "array": list(arr),
                    "explanation": f"Found new minimum: {arr[min_idx]}."
                })
                step_count += 1
                
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            steps.append({
                "step": step_count,
                "action": "swap",
                "indices": [i, min_idx],
                "array": list(arr),
                "explanation": f"Swapping current element {arr[min_idx]} with minimum {arr[i]}."
            })
            step_count += 1
            
        steps.append({
            "step": step_count,
            "action": "sorted",
            "indices": [i],
            "array": list(arr),
            "explanation": f"Element {arr[i]} is now in its sorted position."
        })
        step_count += 1
        
    return steps

def insertion_sort(arr):
    steps = []
    n = len(arr)
    step_count = 1
    
    steps.append({
        "step": 0,
        "action": "initial",
        "indices": [],
        "array": list(arr),
        "explanation": "Starting Insertion Sort."
    })
    
    steps.append({
        "step": step_count,
        "action": "sorted",
        "indices": [0],
        "array": list(arr),
        "explanation": f"First element {arr[0]} is trivially sorted."
    })
    step_count += 1
    
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        
        steps.append({
            "step": step_count,
            "action": "highlight",
            "indices": [i],
            "array": list(arr),
            "explanation": f"Selecting {key} to insert into the sorted portion."
        })
        step_count += 1
        
        while j >= 0 and key < arr[j]:
            steps.append({
                "step": step_count,
                "action": "compare",
                "indices": [j, j+1],
                "array": list(arr),
                "explanation": f"Comparing {key} with {arr[j]}. It is smaller."
            })
            step_count += 1
            
            arr[j + 1] = arr[j]
            steps.append({
                "step": step_count,
                "action": "overwrite",
                "indices": [j+1],
                "array": list(arr),
                "explanation": f"Moving {arr[j]} one position ahead."
            })
            step_count += 1
            j -= 1
            
        arr[j + 1] = key
        steps.append({
            "step": step_count,
            "action": "insert",
            "indices": [j+1],
            "array": list(arr),
            "explanation": f"Inserting {key} at its correct position."
        })
        step_count += 1
        
    return steps

def merge_sort(arr):
    steps = []
    step_count = [1] # Using list to mutate inside nested functions
    
    steps.append({
        "step": 0,
        "action": "initial",
        "indices": [],
        "array": list(arr),
        "explanation": "Starting Merge Sort."
    })
    
    def _merge_sort(A, left, right):
        if left < right:
            mid = (left + right) // 2
            
            steps.append({
                "step": step_count[0],
                "action": "split",
                "indices": list(range(left, right+1)),
                "array": list(A),
                "explanation": f"Splitting array from index {left} to {right} at middle {mid}."
            })
            step_count[0] += 1
            
            _merge_sort(A, left, mid)
            _merge_sort(A, mid + 1, right)
            _merge(A, left, mid, right)

    def _merge(A, left, mid, right):
        L = A[left:mid + 1]
        R = A[mid + 1:right + 1]
        
        i = 0
        j = 0
        k = left
        
        while i < len(L) and j < len(R):
            steps.append({
                "step": step_count[0],
                "action": "compare",
                "indices": [left + i, mid + 1 + j],
                "array": list(A),
                "explanation": f"Comparing {L[i]} from left sub-array and {R[j]} from right sub-array."
            })
            step_count[0] += 1
            
            if L[i] <= R[j]:
                A[k] = L[i]
                explanation = f"Taking {L[i]} from the left sub-array."
                i += 1
            else:
                A[k] = R[j]
                explanation = f"Taking {R[j]} from the right sub-array."
                j += 1
                
            steps.append({
                "step": step_count[0],
                "action": "overwrite",
                "indices": [k],
                "array": list(A),
                "explanation": explanation
            })
            step_count[0] += 1
            k += 1
            
        while i < len(L):
            A[k] = L[i]
            steps.append({
                "step": step_count[0],
                "action": "overwrite",
                "indices": [k],
                "array": list(A),
                "explanation": f"Copying remaining element {L[i]} from left sub-array."
            })
            step_count[0] += 1
            i += 1
            k += 1
            
        while j < len(R):
            A[k] = R[j]
            steps.append({
                "step": step_count[0],
                "action": "overwrite",
                "indices": [k],
                "array": list(A),
                "explanation": f"Copying remaining element {R[j]} from right sub-array."
            })
            step_count[0] += 1
            j += 1
            k += 1
            
        steps.append({
            "step": step_count[0],
            "action": "merged",
            "indices": list(range(left, right+1)),
            "array": list(A),
            "explanation": f"Merged section from index {left} to {right} is now sorted."
        })
        step_count[0] += 1

    _merge_sort(arr, 0, len(arr) - 1)
    return steps

def quick_sort(arr):
    steps = []
    step_count = [1]
    
    steps.append({
        "step": 0,
        "action": "initial",
        "indices": [],
        "array": list(arr),
        "explanation": "Starting Quick Sort."
    })
    
    def _quick_sort(A, low, high):
        if low < high:
            pi = _partition(A, low, high)
            
            steps.append({
                "step": step_count[0],
                "action": "sorted",
                "indices": [pi],
                "array": list(A),
                "explanation": f"Pivot {A[pi]} is now in its correct sorted position."
            })
            step_count[0] += 1
            
            _quick_sort(A, low, pi - 1)
            _quick_sort(A, pi + 1, high)

    def _partition(A, low, high):
        pivot = A[high]
        
        steps.append({
            "step": step_count[0],
            "action": "highlight",
            "indices": [high],
            "array": list(A),
            "explanation": f"Selecting {pivot} at index {high} as the pivot."
        })
        step_count[0] += 1
        
        i = low - 1
        
        for j in range(low, high):
            steps.append({
                "step": step_count[0],
                "action": "compare",
                "indices": [j, high],
                "array": list(A),
                "explanation": f"Comparing current element {A[j]} with pivot {pivot}."
            })
            step_count[0] += 1
            
            if A[j] < pivot:
                i = i + 1
                A[i], A[j] = A[j], A[i]
                
                if i != j:
                    steps.append({
                        "step": step_count[0],
                        "action": "swap",
                        "indices": [i, j],
                        "array": list(A),
                        "explanation": f"Swapping {A[j]} and {A[i]} because {A[i]} is less than pivot."
                    })
                    step_count[0] += 1
                    
        A[i + 1], A[high] = A[high], A[i + 1]
        
        if i + 1 != high:
            steps.append({
                "step": step_count[0],
                "action": "swap",
                "indices": [i + 1, high],
                "array": list(A),
                "explanation": f"Moving pivot {pivot} to its correct position by swapping with {A[high]}."
            })
            step_count[0] += 1
            
        return i + 1

    _quick_sort(arr, 0, len(arr) - 1)
    return steps
