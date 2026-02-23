// visualizer.js
const ALGO_DATA = {
    'bubble_sort': { time_best: 'O(n)', time_avg: 'O(n²)', time_worst: 'O(n²)', space: 'O(1)', target_type: 'none', label: 'Bubble Sort', info: 'Simple swapping sort, terrible for large datasets.' },
    'selection_sort': { time_best: 'O(n²)', time_avg: 'O(n²)', time_worst: 'O(n²)', space: 'O(1)', target_type: 'none', label: 'Selection Sort', info: 'Finds the minimum repeatedly. Rarely used in practice.' },
    'insertion_sort': { time_best: 'O(n)', time_avg: 'O(n²)', time_worst: 'O(n²)', space: 'O(1)', target_type: 'none', label: 'Insertion Sort', info: 'Efficient for small or mostly sorted datasets.' },
    'merge_sort': { time_best: 'O(n log n)', time_avg: 'O(n log n)', time_worst: 'O(n log n)', space: 'O(n)', target_type: 'none', label: 'Merge Sort', info: 'Divide and conquer. Stable sort, good for linked lists.' },
    'quick_sort': { time_best: 'O(n log n)', time_avg: 'O(n log n)', time_worst: 'O(n²)', space: 'O(log n)', target_type: 'none', label: 'Quick Sort', info: 'Usually the fastest sort in practice due to cache locality.' },
    'linear_search': { time_best: 'O(1)', time_avg: 'O(n)', time_worst: 'O(n)', space: 'O(1)', target_type: 'value', label: 'Linear Search', info: 'Basic traversal. Use only on unsorted data.' },
    'binary_search': { time_best: 'O(1)', time_avg: 'O(log n)', time_worst: 'O(log n)', space: 'O(1)', target_type: 'value', label: 'Binary Search', info: 'Requires sorted array. Extremely efficient search method.' },
    'stack': { time_best: 'O(1)', time_avg: 'O(1)', time_worst: 'O(1)', space: 'O(n)', target_type: 'ds', label: 'Stack', info: 'LIFO structure. Used in undo mechanisms and function calls.' },
    'queue': { time_best: 'O(1)', time_avg: 'O(1)', time_worst: 'O(1)', space: 'O(n)', target_type: 'ds', label: 'Queue', info: 'FIFO structure. Used in task scheduling and breadth-first search.' },
    'linked_list': { time_best: 'O(n)', time_avg: 'O(n)', time_worst: 'O(n)', space: 'O(n)', target_type: 'ds', label: 'Linked List', info: 'Dynamic size. O(1) insertions if pointer is known.' }
};

// State Variables
let currentArray = [];
let stepsData = [];
let currentStepIndex = 0;
let isPlaying = false;
let playInterval = null;
let dsState = []; // For Stack/Queue/Linked List

// DOM Elements
const visArea = document.getElementById('visualizationArea');
const explanationText = document.getElementById('explanationText');
const stepCounter = document.getElementById('stepCounter');
const traceLog = document.getElementById('traceLog');

// Controls
const speedControl = document.getElementById('speedControl');
const btnPlayPause = document.getElementById('btnPlayPause');
const btnNextStep = document.getElementById('btnNextStep');
const btnReset = document.getElementById('btnReset');
const btnGenerate = document.getElementById('btnGenerate');
const btnCustom = document.getElementById('btnCustom');
const customInput = document.getElementById('customInput');

// DS Controls
const dsInputValue = document.getElementById('dsInputValue');
const btnDsMain = document.getElementById('btnDsMain');
const btnDsSecondary = document.getElementById('btnDsSecondary');
const btnDsTraverse = document.getElementById('btnDsTraverse');

// Init Panel
function initPanel() {
    const data = ALGO_DATA[ALGO_NAME];
    if (data) {
        document.getElementById('compTimeBest').textContent = data.time_best;
        document.getElementById('compTimeAvg').textContent = data.time_avg;
        document.getElementById('compTimeWorst').textContent = data.time_worst;
        document.getElementById('compSpace').textContent = data.space;
        document.getElementById('interviewInsights').textContent = data.info;
        
        // Setup placeholders based on required target
        if (customInput && data.target_type === 'value') {
            customInput.placeholder = "Target value (e.g. 7)";
        }
    }
}

// Render Functions
function renderArrayBar(val, maxVal) {
    const el = document.createElement('div');
    el.className = 'array-bar';
    const minHeight = 20; // 20px min height for 0 or small values
    const scaledHeight = maxVal > 0 ? (val / maxVal) * 300 : 0;
    el.style.height = `${minHeight + scaledHeight}px`;
    el.innerText = val;
    return el;
}

function renderDSNode(val) {
    const el = document.createElement('div');
    el.className = 'ds-node';
    el.innerText = val;
    return el;
}

function drawState(stateObj) {
    visArea.innerHTML = '';
    const arr = stateObj.array || [];
    const action = stateObj.action;
    const indices = stateObj.indices || [];
    
    explanationText.innerText = stateObj.explanation || '';
    stepCounter.innerText = `Step ${stateObj.step} of ${stepsData.length - 1 > 0 ? stepsData.length - 1 : 0}`;
    
    // Log
    if (stateObj.explanation) {
        const logEntry = document.createElement('div');
        logEntry.innerText = `[${stateObj.step}] ${stateObj.explanation}`;
        traceLog.appendChild(logEntry);
        traceLog.scrollTop = traceLog.scrollHeight;
    }

    if (ALGO_CATEGORY === 'data_structure') {
        const dsContainer = document.createElement('div');
        dsContainer.className = 'ds-container';
        
        if (ALGO_NAME === 'stack') {
            // Display vertically for stack
            dsContainer.style.flexDirection = 'column-reverse';
        }
        
        arr.forEach((val, idx) => {
            const node = renderDSNode(val);
            if (indices.includes(idx)) {
                if (action === 'highlight' || action === 'traverse') node.classList.add('highlight');
                if (action === 'push' || action === 'enqueue') node.classList.add('active');
            }
            dsContainer.appendChild(node);
            
            if (ALGO_NAME === 'linked_list' && idx < arr.length - 1) {
                const arrow = document.createElement('div');
                arrow.className = 'ds-arrow';
                arrow.innerHTML = '&rarr;';
                dsContainer.appendChild(arrow);
            }
        });
        visArea.appendChild(dsContainer);
    } else {
        const maxVal = Math.max(...arr, 1);
        arr.forEach((val, idx) => {
            const bar = renderArrayBar(val, maxVal);
            
            // Apply styling based on action
            if (indices.includes(idx)) {
                if (action === 'compare') bar.classList.add('comparing');
                else if (action === 'swap' || action === 'overwrite' || action === 'insert') bar.classList.add('swapping');
                else if (action === 'sorted' || action === 'found') bar.classList.add('sorted');
                else if (action === 'highlight' || action === 'bounds' || action === 'split') bar.classList.add('highlight');
            }
            
            if (action === 'complete' || action === 'merged') {
                 if (indices.includes(idx) || indices.length === 0) bar.classList.add('sorted');
            }
            
            visArea.appendChild(bar);
        });
    }
}

// Playback Logic
function nextStep() {
    if (currentStepIndex < stepsData.length - 1) {
        currentStepIndex++;
        drawState(stepsData[currentStepIndex]);
    } else {
        stopPlay();
        if (btnPlayPause) btnPlayPause.innerText = 'Play';
    }
}

function prevStep() {
    if (currentStepIndex > 0) {
        currentStepIndex--;
        drawState(stepsData[currentStepIndex]);
    }
}

function startPlay() {
    if (currentStepIndex >= stepsData.length - 1) {
        currentStepIndex = 0; // Reset if at end
        traceLog.innerHTML = '';
    }
    isPlaying = true;
    if (btnPlayPause) btnPlayPause.innerText = 'Pause';
    
    // Dynamic Speed
    const speed = speedControl ? parseInt(speedControl.value) : 500;
    
    playInterval = setInterval(() => {
        nextStep();
    }, speed);
}

function stopPlay() {
    isPlaying = false;
    if (btnPlayPause) btnPlayPause.innerText = 'Play';
    clearInterval(playInterval);
}

function togglePlay() {
    if (isPlaying) stopPlay();
    else startPlay();
}

// Handle Speed Change
if (speedControl) {
    speedControl.addEventListener('change', () => {
        if (isPlaying) {
            stopPlay();
            startPlay();
        }
    });
}

// Fetch Logic
async function fetchSortingSteps(arr) {
    const res = await fetch('/api/sort', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ array: arr, algo: ALGO_NAME })
    });
    const data = await res.json();
    return data.steps || [];
}

async function fetchSearchingSteps(arr, target) {
    const res = await fetch('/api/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ array: arr, target: parseInt(target), algo: ALGO_NAME })
    });
    const data = await res.json();
    return data.steps || [];
}

async function fetchDataStructureSteps(action, val = null) {
    const res = await fetch('/api/data_structure', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type: ALGO_NAME, action: action, state: dsState, value: val ? parseInt(val) : null })
    });
    const data = await res.json();
    if (data.new_state) dsState = data.new_state;
    return data.steps || [];
}

async function generateRandomArray() {
    const res = await fetch('/api/generate_array?size=15&min=1&max=50');
    const data = await res.json();
    return data.array || [];
}

// Handlers
async function handleGenerate() {
    stopPlay();
    currentArray = await generateRandomArray();
    setupVisualization();
}

async function handleCustom() {
    stopPlay();
    const val = customInput.value;
    if (!val) return;
    
    const info = ALGO_DATA[ALGO_NAME];
    
    if (info.target_type === 'value') {
        // Just start search with current array and target value
        const target = val;
        stepsData = await fetchSearchingSteps(currentArray, target);
        startSequence();
    } else {
        // Assume val is comma separated array
        const parsed = val.split(',').map(item => parseInt(item.trim())).filter(n => !isNaN(n));
        if (parsed.length > 0) {
            currentArray = parsed;
            setupVisualization();
        } else {
            alert('Invalid array format. Use comma separated numbers like 5,2,8');
        }
    }
}

async function setupVisualization() {
    traceLog.innerHTML = '';
    currentStepIndex = 0;
    
    const info = ALGO_DATA[ALGO_NAME];
    if (info.target_type === 'none') {
        stepsData = await fetchSortingSteps(currentArray);
        drawState(stepsData[0] || {array: currentArray, step: 0, action: 'initial', explanation: 'Ready to sort.'});
    } else {
        // Set state for searching, wait for target
        drawState({array: currentArray, step: 0, action: 'initial', explanation: 'Array generated. Enter target value to search.'});
        if (customInput) customInput.value = '';
    }
}

function startSequence() {
    currentStepIndex = 0;
    traceLog.innerHTML = '';
    if (stepsData.length > 0) {
        drawState(stepsData[0]);
        // Auto play on search? Let user hit play
    }
}

async function handleDSAction(action) {
    stopPlay();
    const val = dsInputValue ? dsInputValue.value : null;
    if ((action === 'push' || action === 'enqueue') && !val) {
        alert("Please enter a value.");
        return;
    }
    
    stepsData = await fetchDataStructureSteps(action, val);
    if (dsInputValue) dsInputValue.value = '';
    
    currentStepIndex = 0;
    traceLog.innerHTML = '';
    if (stepsData.length > 0) {
        drawState(stepsData[0]);
        startPlay(); // Auto-play the steps for this action
    }
}

// Event Listeners
if (btnPlayPause) btnPlayPause.addEventListener('click', togglePlay);
if (btnNextStep) btnNextStep.addEventListener('click', () => { stopPlay(); nextStep(); });
if (btnReset) btnReset.addEventListener('click', () => { stopPlay(); setupVisualization(); if (ALGO_CATEGORY === 'data_structure') { dsState = []; drawState({array: dsState, step: 0, action: 'initial', explanation: 'Reset.'}); traceLog.innerHTML = ''; } });
if (btnGenerate) btnGenerate.addEventListener('click', handleGenerate);
if (btnCustom) btnCustom.addEventListener('click', handleCustom);

// Data structure specific buttons handling differences in ALGO_NAME
if (btnDsMain) {
    const mainAction = ALGO_NAME === 'stack' ? 'push' : (ALGO_NAME === 'queue' ? 'enqueue' : 'push');
    btnDsMain.innerText = mainAction.charAt(0).toUpperCase() + mainAction.slice(1);
    btnDsMain.addEventListener('click', () => handleDSAction(mainAction));
}
if (btnDsSecondary) {
    const secAction = ALGO_NAME === 'stack' ? 'pop' : (ALGO_NAME === 'queue' ? 'dequeue' : 'pop');
    btnDsSecondary.innerText = secAction.charAt(0).toUpperCase() + secAction.slice(1);
    btnDsSecondary.addEventListener('click', () => handleDSAction(secAction));
    
    if (ALGO_NAME === 'linked_list') {
        btnDsMain.style.display = 'none';
        btnDsSecondary.style.display = 'none';
        if (dsInputValue) dsInputValue.placeholder = "Init comma separated list";
    }
}

if (btnDsTraverse) {
    btnDsTraverse.addEventListener('click', () => {
         if (ALGO_NAME === 'linked_list' && dsInputValue.value) {
            // Set init
            const parsed = dsInputValue.value.split(',').map(item => parseInt(item.trim())).filter(n => !isNaN(n));
            dsState = parsed;
            dsInputValue.value = '';
         }
         handleDSAction('traverse');
    });
    if (ALGO_NAME !== 'linked_list') btnDsTraverse.style.display = 'none';
}


// Initialization
initPanel();
if (ALGO_CATEGORY === 'sorting') {
    handleGenerate();
} else if (ALGO_CATEGORY === 'searching') {
    if (ALGO_NAME === 'binary_search') {
        // Generate pre-sorted
         fetch('/api/generate_array?size=15&min=1&max=50')
            .then(res => res.json())
            .then(data => {
                currentArray = data.array.sort((a,b)=>a-b);
                setupVisualization();
                explanationText.innerText = "Sorted array generated. Enter a target value to Search.";
            });
    } else {
        handleGenerate();
        explanationText.innerText = "Array generated. Enter a target value to Search.";
    }
} else if (ALGO_CATEGORY === 'data_structure') {
     drawState({array: [], step: 0, action: 'initial', explanation: 'Data Structure Empty.'});
}
