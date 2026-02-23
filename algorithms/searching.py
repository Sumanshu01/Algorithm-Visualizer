def linear_search(arr, target):
    steps = []
    step_count = 1
    
    steps.append({
        "step": 0,
        "action": "initial",
        "indices": [],
        "array": list(arr),
        "explanation": f"Starting Linear Search for target: {target}."
    })
    
    for i in range(len(arr)):
        steps.append({
            "step": step_count,
            "action": "compare",
            "indices": [i],
            "array": list(arr),
            "explanation": f"Checking if element at index {i} ({arr[i]}) equals target ({target})."
        })
        step_count += 1
        
        if arr[i] == target:
            steps.append({
                "step": step_count,
                "action": "found",
                "indices": [i],
                "array": list(arr),
                "explanation": f"Target {target} found at index {i}!"
            })
            return steps
            
    steps.append({
        "step": step_count,
        "action": "not_found",
        "indices": [],
        "array": list(arr),
        "explanation": f"Target {target} was not found in the array."
    })
    return steps

def binary_search(arr, target):
    steps = []
    step_count = 1
    
    steps.append({
        "step": 0,
        "action": "initial",
        "indices": [],
        "array": list(arr),
        "explanation": f"Starting Binary Search for target: {target}. Array must be sorted."
    })
    
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        steps.append({
            "step": step_count,
            "action": "bounds",
            "indices": [left, right, mid], 
            "array": list(arr),
            "explanation": f"Search bounds: left={left}, right={right}. Checking middle element at index {mid} ({arr[mid]})."
        })
        step_count += 1
        
        steps.append({
            "step": step_count,
            "action": "compare",
            "indices": [mid],
            "array": list(arr),
            "explanation": f"Comparing middle element {arr[mid]} with target {target}."
        })
        step_count += 1
        
        if arr[mid] == target:
            steps.append({
                "step": step_count,
                "action": "found",
                "indices": [mid],
                "array": list(arr),
                "explanation": f"Target {target} found at index {mid}!"
            })
            return steps
            
        elif arr[mid] < target:
            left = mid + 1
            steps.append({
                "step": step_count,
                "action": "adjust_bounds",
                "indices": [left, right],
                "array": list(arr),
                "explanation": f"{arr[mid]} is less than {target}, moving left boundary to index {left}."
            })
            step_count += 1
        else:
            right = mid - 1
            steps.append({
                "step": step_count,
                "action": "adjust_bounds",
                "indices": [left, right],
                "array": list(arr),
                "explanation": f"{arr[mid]} is greater than {target}, moving right boundary to index {right}."
            })
            step_count += 1
            
    steps.append({
        "step": step_count,
        "action": "not_found",
        "indices": [],
        "array": list(arr),
        "explanation": f"Target {target} was not found in the array."
    })
    return steps
