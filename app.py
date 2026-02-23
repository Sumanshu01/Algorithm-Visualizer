from flask import Flask, render_template, request, jsonify
from algorithms.sorting import bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort
from algorithms.searching import linear_search, binary_search
from algorithms.data_structures import stack_operation, queue_operation, linked_list_traversal
import random

app = Flask(__name__)
app.secret_key = 'algoloom_secret'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/selection')
def selection():
    algo = request.args.get('algo', 'bubble_sort')
    category = request.args.get('category', 'sorting')
    return render_template('selection.html', algo=algo, category=category)

@app.route('/visualizer')
def visualizer():
    algo = request.args.get('algo', 'bubble_sort')
    category = request.args.get('category', 'sorting')
    return render_template('visualizer.html', algo=algo, category=category)

@app.route('/api/sort', methods=['POST'])
def api_sort():
    data = request.json
    arr = data.get('array', [])
    algo = data.get('algo', 'bubble_sort')
    
    # Use a copy to avoid mutating original if needed though we return steps
    steps = []
    if algo == 'bubble_sort':
        steps = bubble_sort(arr[:])
    elif algo == 'selection_sort':
        steps = selection_sort(arr[:])
    elif algo == 'insertion_sort':
        steps = insertion_sort(arr[:])
    elif algo == 'merge_sort':
        steps = merge_sort(arr[:])
    elif algo == 'quick_sort':
        steps = quick_sort(arr[:])
    else:
        return jsonify({'error': 'Algorithm not found'}), 400
        
    return jsonify({'steps': steps})

@app.route('/api/search', methods=['POST'])
def api_search():
    data = request.json
    arr = data.get('array', [])
    target = data.get('target', None)
    algo = data.get('algo', 'linear_search')
    
    if target is None:
        return jsonify({'error': 'Target not provided'}), 400
        
    steps = []
    if algo == 'linear_search':
        steps = linear_search(arr, target)
    elif algo == 'binary_search':
        # Binary search requires sorted array usually, 
        # but simulation should either sort it or assume sorted.
        # The frontend should ideally send a sorted array for binary search.
        steps = binary_search(arr, target)
    else:
        return jsonify({'error': 'Algorithm not found'}), 400
        
    return jsonify({'steps': steps})

@app.route('/api/generate_array', methods=['GET'])
def generate_array():
    size = int(request.args.get('size', 10))
    min_val = int(request.args.get('min', 10))
    max_val = int(request.args.get('max', 100))
    
    # Generate unique values for better sorting visualization
    if size > (max_val - min_val + 1):
        size = max_val - min_val + 1
        
    arr = random.sample(range(min_val, max_val + 1), size)
    return jsonify({'array': arr})

@app.route('/api/data_structure', methods=['POST'])
def api_data_structure():
    data = request.json
    ds_type = data.get('type') # stack, queue, linked_list
    action = data.get('action') # push, pop, enqueue, dequeue, traverse
    state = data.get('state', [])
    val = data.get('value', None)
    
    steps = []
    new_state = list(state)
    
    if ds_type == 'stack':
        steps, new_state = stack_operation(state, action, val)
    elif ds_type == 'queue':
        steps, new_state = queue_operation(state, action, val)
    elif ds_type == 'linked_list':
        if action == 'traverse':
            steps = linked_list_traversal(state)
        # Assuming other simple ops can just update the array from frontend, but simulate traverse
    else:
         return jsonify({'error': 'Unknown data structure'}), 400
         
    return jsonify({'steps': steps, 'new_state': new_state})

if __name__ == '__main__':
    app.run(debug=True)
