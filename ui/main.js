let currentSource = "examples/sample.cbl";

async function uploadFile() {
    const fileInput = document.getElementById('file-upload');
    if (!fileInput.files[0]) return;

    updateStatus("Uploading...");
    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    try {
        const response = await fetch('http://127.0.0.1:8000/upload', {
            method: 'POST',
            body: formData
        });
        const data = await response.json();
        currentSource = data.filename;
        document.getElementById('current-file-label').innerText = `Active: ${data.filename}`;
        updateStatus("File Ready", "success");
    } catch (e) {
        updateStatus("Upload Failed", "error");
        console.error(e);
    }
}

async function runAnalyze() {
    updateStatus("Analyzing...");
    try {
        const response = await fetch(`http://127.0.0.1:8000/analyze?source=${currentSource}`, { method: 'POST' });
        const data = await response.json();
        const terminal = document.getElementById('terminal-output');
        terminal.innerText = data.output;
        updateStatus("Analysis Complete", "success");
    } catch (e) {
        updateStatus("Error", "error");
        console.error(e);
    }
}

async function runOrchestrate() {
    updateStatus("Orchestrating...");
    try {
        const response = await fetch(`http://127.0.0.1:8000/orchestrate?source=${currentSource}`, { method: 'POST' });
        const data = await response.json();
        const terminal = document.getElementById('terminal-output');
        terminal.innerText = data.output;
        updateStatus("Transformation Verified", "success");
        await fetchResults();
    } catch (e) {
        updateStatus("Error", "error");
        console.error(e);
    }
}

async function fetchResults() {
    try {
        const response = await fetch('http://127.0.0.1:8000/results');
        const data = await response.json();
        const resultsContainer = document.getElementById('results-list');
        resultsContainer.innerHTML = '';
        
        data.files.forEach(file => {
            const btn = document.createElement('button');
            btn.className = 'btn-outline';
            btn.style.width = '100%';
            btn.style.marginTop = '0.5rem';
            btn.style.fontSize = '0.75rem';
            btn.innerText = `Download ${file}`;
            btn.onclick = () => window.open(`http://127.0.0.1:8000/download/${file}`);
            resultsContainer.appendChild(btn);
        });
    } catch (e) {
        console.error("Failed to fetch results:", e);
    }
}

function updateStatus(text, type = "info") {
    const badge = document.querySelector('.status-badge');
    badge.innerText = text;
    if (type === "success") {
        badge.style.borderColor = "var(--success)";
        badge.style.color = "var(--success)";
    } else if (type === "error") {
        badge.style.borderColor = "var(--error)";
        badge.style.color = "var(--error)";
    } else {
        badge.style.borderColor = "var(--primary)";
        badge.style.color = "var(--primary)";
    }
}
