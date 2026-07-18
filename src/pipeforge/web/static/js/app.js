let pipeline = {
    name: "Pipeline",
    on: ["push"],
    jobs: []
};

let nodes = [];
let selectedNodeId = null;

const addJobBtn = document.getElementById('add-job-btn');
const nodesLayer = document.getElementById('nodes-layer');
const propertiesPanel = document.getElementById('properties-panel');
const closePanelBtn = document.getElementById('close-panel');

function renderNodes() {
    nodesLayer.innerHTML = '';
    pipeline.jobs.forEach(job => {
        const node = document.createElement('div');
        node.className = `job-node ${selectedNodeId === job.id ? 'selected' : ''}`;
        node.style.left = `${job.x || 100}px`;
        node.style.top = `${job.y || 100}px`;
        node.id = `node-${job.id}`;
        
        node.innerHTML = `
            <div class="title">${job.name || job.id}</div>
            <div class="subtitle">${job.steps.length} steps</div>
        `;
        
        // Simple drag functionality
        let isDragging = false;
        let startX, startY;
        
        node.addEventListener('mousedown', (e) => {
            isDragging = true;
            startX = e.clientX - (job.x || 100);
            startY = e.clientY - (job.y || 100);
            selectNode(job.id);
            e.stopPropagation();
        });
        
        document.addEventListener('mousemove', (e) => {
            if (!isDragging) return;
            job.x = e.clientX - startX;
            job.y = e.clientY - startY;
            node.style.left = `${job.x}px`;
            node.style.top = `${job.y}px`;
        });
        
        document.addEventListener('mouseup', () => {
            isDragging = false;
        });
        
        nodesLayer.appendChild(node);
    });
}

function selectNode(id) {
    selectedNodeId = id;
    renderNodes();
    updatePropertiesPanel();
}

function updatePropertiesPanel() {
    if (!selectedNodeId) {
        propertiesPanel.classList.add('hidden');
        return;
    }
    propertiesPanel.classList.remove('hidden');
    
    const job = pipeline.jobs.find(j => j.id === selectedNodeId);
    document.getElementById('prop-id').value = job.id;
    document.getElementById('prop-name').value = job.name;
    document.getElementById('prop-runs-on').value = job.runs_on || 'ubuntu-latest';
    
    const stepsContainer = document.getElementById('steps-container');
    stepsContainer.innerHTML = '';
    job.steps.forEach((step, index) => {
        const stepDiv = document.createElement('div');
        stepDiv.className = 'step-item';
        stepDiv.innerHTML = `
            <input type="text" placeholder="Step Name" value="${step.name || ''}" onchange="updateStep(${index}, 'name', this.value)">
            <input type="text" placeholder="Uses (e.g. actions/checkout@v3)" value="${step.uses || ''}" onchange="updateStep(${index}, 'uses', this.value)">
            <input type="text" placeholder="Run command" value="${step.run || ''}" onchange="updateStep(${index}, 'run', this.value)">
        `;
        stepsContainer.appendChild(stepDiv);
    });
    
    generateYAML();
}

window.updateStep = (index, field, value) => {
    const job = pipeline.jobs.find(j => j.id === selectedNodeId);
    job.steps[index][field] = value;
    generateYAML();
};

document.getElementById('add-step-btn').addEventListener('click', () => {
    if (!selectedNodeId) return;
    const job = pipeline.jobs.find(j => j.id === selectedNodeId);
    job.steps.push({ name: 'New Step', run: 'echo "hello"' });
    updatePropertiesPanel();
    renderNodes();
    generateYAML();
});

// Update job properties
['id', 'name', 'runs-on'].forEach(prop => {
    const el = document.getElementById(`prop-${prop}`);
    if (el) {
        el.addEventListener('change', (e) => {
            if (!selectedNodeId) return;
            const job = pipeline.jobs.find(j => j.id === selectedNodeId);
            if (prop === 'runs-on') job.runs_on = e.target.value;
            else job[prop] = e.target.value;
            
            if (prop === 'id') selectedNodeId = e.target.value; // simplistic ID update handling
            
            renderNodes();
            generateYAML();
        });
    }
});

closePanelBtn.addEventListener('click', () => {
    selectedNodeId = null;
    propertiesPanel.classList.add('hidden');
    renderNodes();
});

addJobBtn.addEventListener('click', () => {
    const newId = `job-${Date.now()}`;
    pipeline.jobs.push({
        id: newId,
        name: 'New Job',
        runs_on: 'ubuntu-latest',
        steps: [],
        x: 100 + pipeline.jobs.length * 20,
        y: 100 + pipeline.jobs.length * 20
    });
    selectNode(newId);
});

async function generateYAML() {
    const platform = document.getElementById('platform-select').value;
    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ platform, pipeline })
        });
        const data = await response.json();
        const codeEl = document.getElementById('yaml-code');
        
        if (data.yaml) {
            codeEl.textContent = data.yaml;
            codeEl.removeAttribute('data-highlighted');
            hljs.highlightElement(codeEl);
        } else if (data.error) {
            codeEl.textContent = `Error: ${data.error}`;
        }
    } catch (e) {
        console.error(e);
    }
}

document.getElementById('platform-select').addEventListener('change', generateYAML);
document.getElementById('canvas-container').addEventListener('click', (e) => {
    if (e.target.id === 'canvas-container' || e.target.id === 'nodes-layer') {
        selectedNodeId = null;
        renderNodes();
        updatePropertiesPanel();
    }
});

// Init
addJobBtn.click(); // Add initial job
