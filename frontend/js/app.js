async function analyzeURL() {
    const urlInput = document.getElementById('urlInput').value.trim();
    
    if (!urlInput) {
        alert("Please input a URL first!");
        return;
    }

    const loader = document.getElementById('loader');
    const resultCard = document.getElementById('resultCard');
    const analyzeBtn = document.getElementById('analyzeBtn');

    loader.classList.remove('hidden');
    resultCard.classList.add('hidden');
    analyzeBtn.disabled = true;

    try {
        const isLocal = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1';
        const apiUrl = isLocal ? 'http://localhost:8000/analyze' : '/analyze';

        const response = await fetch(apiUrl, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url: urlInput, model_type: "decision_tree" })
        });

        if (!response.ok) throw new Error("Error analyzing URL");

        const data = await response.json();
        displayResult(data);
    } catch (error) {
        alert("Error Occured: " + error.message);
    } finally {
        loader.classList.add('hidden');
        analyzeBtn.disabled = false;
    }
}