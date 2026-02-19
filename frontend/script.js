/**
 * Safelens Frontend Controller
 * Connects to FastAPI backend at http://127.0.0.1:8000/redact
 */

document.addEventListener('DOMContentLoaded', () => {
    // Initialize background decorative elements
    createBgBlocks();

    // Toggle interaction simulation for sidebar settings
    document.querySelectorAll('.toggle').forEach(t => {
        t.addEventListener('click', () => t.classList.toggle('active'));
    });
});

/**
 * Background Block Animation Generator
 */
function createBgBlocks() {
    const bgBlocks = document.getElementById('bgBlocks');
    if (!bgBlocks) return;

    for (let i = 0; i < 15; i++) {
        const block = document.createElement('div');
        block.className = 'bg-block';
        const size = Math.random() * 40 + 20;
        block.style.width = `${size}px`;
        block.style.height = `${size}px`;
        block.style.left = `${Math.random() * 100}%`;
        block.style.animationDelay = `${Math.random() * 20}s`;
        block.style.animationDuration = `${15 + Math.random() * 10}s`;
        bgBlocks.appendChild(block);
    }
}

/**
 * Main Sanitize Execution
 * Triggered by Sanitize button onclick
 */
async function sanitizeText() {
    const inputEl = document.getElementById('inputText');
    const outputEl = document.getElementById('outputText');
    const eyelidEl = document.getElementById('eyelid');
    const arrowEl = document.getElementById('arrow');
    const scanBtn = document.getElementById('scanBtn');
    const outputBox = document.getElementById('outputBox');
    const supportMsg = document.getElementById('supportMsg');
    const inputBox = document.getElementById('inputBox');

    const text = inputEl.value.trim();
    if (!text) {
        alert("Please enter text to scan.");
        return;
    }

    // 1. UI State: Start Scanning
    scanBtn.disabled = true;
    inputBox.classList.add('scanning');
    outputBox.classList.remove('scanned-v');
    arrowEl.classList.add('hidden');
    supportMsg.classList.add('hidden');

    try {
        // 2. Send request to FastAPI backend (Raw Text)
        const response = await fetch("https://safelens-ai.onrender.com/redact", {
            method: "POST",
            headers: {
                "Content-Type": "text/plain"
            },
            body: text
        });

        if (!response.ok) {
            throw new Error(`Server Error: ${response.status}`);
        }

        const sanitizedResult = await response.text();

        // 3. Synchronization Delay
        // Ensure eyelid stays closed for at least 1.6s for visual impact
        await new Promise(r => setTimeout(r, 1600));

        // 4. UI State: Success Reveal
        inputBox.classList.remove('scanning');
        arrowEl.classList.remove('hidden');
        outputBox.classList.add('scanned-v');
        outputEl.innerText = sanitizedResult;

        // Mental health check (Frontend logic preserved)
        if (detectMentalHealthRisk(text)) {
            supportMsg.classList.remove('hidden');
        }

        addToHistory(text);

    } catch (error) {
        console.error("Redaction failed:", error);
        alert("Failed to connect to Safelens backend. Please ensure the server is running at http://127.0.0.1:8000");

        // Reopen eyelid on error as requested
        inputBox.classList.remove('scanning');
    } finally {
        scanBtn.disabled = false;
    }
}

/**
 * Audit Log Helper
 */
function addToHistory(txt) {
    const historyList = document.getElementById('historyList');
    if (!historyList) return;

    const div = document.createElement('div');
    div.className = 'history-item';
    const preview = txt.length > 15 ? txt.substring(0, 12) + '...' : txt;
    div.innerHTML = `
        <i class="fas fa-history"></i>
        <div class="item-info">
            <span>Scan: ${preview}</span>
            <small>Just now</small>
        </div>
    `;
    historyList.insertBefore(div, historyList.firstChild);
}

/**
 * Wellness Detection Helper
 */
function detectMentalHealthRisk(text) {
    const keywords = [
        'depressed', 'anxious', 'suicide', 'self-harm', 'hurt myself',
        'hopeless', 'panic', 'trauma', 'depressing', 'kill myself',
        'struggling', 'worthless', 'giving up', 'pain'
    ];
    const lowerText = text.toLowerCase();
    return keywords.some(word => lowerText.includes(word));
}
