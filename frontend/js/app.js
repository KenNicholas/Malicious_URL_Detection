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

function displayResult(data) {
    const resultCard = document.getElementById('resultCard');
    const resultLabel = document.getElementById('resultLabel');
    const confidenceValue = document.getElementById('confidenceValue');
    const confidenceBar = document.getElementById('confidenceBar');
    const recommendation = document.getElementById('resultRecommendation');
    const modelUsedText = document.getElementById('modelUsedText');

    modelUsedText.textContent = "Decision Tree";

    resultLabel.className = 'result-badge';

    if (data.category_id === 0) {
        resultLabel.textContent = "✅ " + data.category_name;
        resultLabel.classList.add('status-benign');
        recommendation.textContent = "This URL is safe to visit. No suspicious lexical patterns or characters were found.";
    } else if (data.category_id === 1) {
        resultLabel.textContent = "⚠️ " + data.category_name;
        resultLabel.classList.add('status-defacement');
        recommendation.textContent = "Caution! This URL shows indications of web defacement activity.";
    } else if (data.category_id === 2) {
        resultLabel.textContent = "🎣 " + data.category_name;
        resultLabel.classList.add('status-phishing');
        recommendation.textContent = "Warning! This URL is highly likely a Phishing site attempting to steal your credentials.";
    } else {
        resultLabel.textContent = "🦠 " + data.category_name;
        resultLabel.classList.add('status-malware');
        recommendation.textContent = "DANGER! This URL is indicated to be distributing Malware. Do not access this link.";
    }

    confidenceValue.textContent = data.confidence + "%";
    
    setTimeout(() => {
        confidenceBar.style.width = data.confidence + "%";
        confidenceBar.style.backgroundColor = data.category_id === 0 ? "#10b981" : "#ef4444";
    }, 100);

    resultCard.classList.remove('hidden');
}