def stack_operation(stack, action, val=None):
    steps = []
    current = list(stack)
    steps.append({
        "step": 0,
        "action": "initial",
        "array": current[:],
        "explanation": "Initial stack state."
    })
    
    if action == 'push':
        steps.append({
            "step": 1,
            "action": "highlight",
            "array": current[:],
            "explanation": f"Preparing to push {val} onto the top."
        })
        current.append(val)
        steps.append({
            "step": 2,
            "action": "push",
            "array": current[:],
            "explanation": f"Pushed {val}. New top is {val}."
        })
    elif action == 'pop':
        if not current:
            steps.append({
                "step": 1,
                "action": "error",
                "array": current[:],
                "explanation": "Stack underflow! Cannot pop from an empty stack."
            })
        else:
            steps.append({
                "step": 1,
                "action": "highlight",
                "array": current[:],
                "explanation": f"Preparing to pop the top element {current[-1]}."
            })
            popped = current.pop()
            steps.append({
                "step": 2,
                "action": "pop",
                "array": current[:],
                "explanation": f"Popped {popped}. Element removed from top."
            })
            
    return steps, current

def queue_operation(queue, action, val=None):
    steps = []
    current = list(queue)
    steps.append({
        "step": 0,
        "action": "initial",
        "array": current[:],
        "explanation": "Initial queue state."
    })
    
    if action == 'enqueue':
        steps.append({
            "step": 1,
            "action": "highlight",
            "array": current[:],
            "explanation": f"Preparing to enqueue {val} at the rear."
        })
        current.append(val)
        steps.append({
            "step": 2,
            "action": "enqueue",
            "array": current[:],
            "explanation": f"Enqueued {val}. It is now at the rear of the queue."
        })
    elif action == 'dequeue':
        if not current:
            steps.append({
                "step": 1,
                "action": "error",
                "array": current[:],
                "explanation": "Queue underflow! Cannot dequeue from an empty queue."
            })
        else:
            steps.append({
                "step": 1,
                "action": "highlight",
                "array": current[:],
                "explanation": f"Preparing to dequeue the front element {current[0]}."
            })
            dequeued = current.pop(0)
            steps.append({
                "step": 2,
                "action": "dequeue",
                "array": current[:],
                "explanation": f"Dequeued {dequeued}. Element removed from front."
            })
            
    return steps, current

def linked_list_traversal(linked_list):
    # linked_list parameter is represented as an array of values
    steps = []
    
    steps.append({
        "step": 0,
        "action": "initial",
        "array": linked_list,
        "explanation": "Starting Linked List traversal."
    })
    
    if not linked_list:
        steps.append({
            "step": 1,
            "action": "end",
            "array": linked_list,
            "explanation": "Linked list is empty."
        })
        return steps
        
    for i in range(len(linked_list)):
        steps.append({
            "step": i + 1,
            "action": "traverse",
            "indices": [i],
            "array": linked_list,
            "explanation": f"Traversing node {i} with value {linked_list[i]}."
        })
        
    steps.append({
        "step": len(linked_list) + 1,
        "action": "end",
        "array": linked_list,
        "explanation": "Reached the end of the linked list. Traversal complete."
    })
    return steps
