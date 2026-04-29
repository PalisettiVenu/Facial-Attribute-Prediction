// Global variables
let originalPath = "";
let meshPath = "";
let currentAnalysisData = null; // Stores the JSON response for PDF generation

document.addEventListener('DOMContentLoaded', () => {
    const uploadArea = document.getElementById('upload-area');
    const fileInput = document.getElementById('file-input');
    
    // Trigger file input when clicking the box
    uploadArea.addEventListener('click', () => fileInput.click());

    // Handle File Selection
    fileInput.addEventListener('change', (e) => {
        if(e.target.files.length > 0){
            handleUpload(e.target.files[0]);
        }
    });
});

function handleUpload(file) {
    const formData = new FormData();
    formData.append('file', file);

    // Show Loading Animation
    document.getElementById('loading').style.display = 'block';
    document.getElementById('result-panel').style.display = 'none';
    document.getElementById('preview-container').style.display = 'none';

    fetch('/analyze', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        // Hide Loading
        document.getElementById('loading').style.display = 'none';

        if(data.error) {
            alert(data.error);
            return;
        }

        // STORE DATA FOR REPORT GENERATION
        currentAnalysisData = data;

        // 1. Update Images
        originalPath = data.original_image;
        meshPath = data.processed_image;
        
        // Default show mesh version
        document.getElementById('main-image').src = meshPath; 
        document.getElementById('preview-container').style.display = 'block';
        document.getElementById('btn-mesh').classList.add('active');
        document.getElementById('btn-orig').classList.remove('active');

        // 2. Populate Stats
        document.getElementById('val-race').innerText = data.data.dominant_race;
        document.getElementById('val-age').innerText = data.data.age;
        document.getElementById('val-gender').innerText = data.data.gender;

        // 3. Render Chart
        renderChart(data.data.race_probs);

        // Show Result Panel
        document.getElementById('result-panel').style.display = 'block';
    })
    .catch(err => {
        console.error(err);
        alert("Server Error");
        document.getElementById('loading').style.display = 'none';
    });
}

function switchView(type) {
    const img = document.getElementById('main-image');
    const btnOrig = document.getElementById('btn-orig');
    const btnMesh = document.getElementById('btn-mesh');

    if (type === 'original') {
        img.src = originalPath;
        btnOrig.classList.add('active');
        btnMesh.classList.remove('active');
    } else {
        img.src = meshPath;
        btnMesh.classList.add('active');
        btnOrig.classList.remove('active');
    }
}

function downloadReport() {
    if (!currentAnalysisData) {
        alert("No analysis data found!");
        return;
    }

    const btn = document.getElementById('btn-download');
    btn.innerText = "Generating PDF...";
    btn.disabled = true;

    fetch('/download_report', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(currentAnalysisData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // Automatically trigger download
            const link = document.createElement('a');
            link.href = data.pdf_url;
            link.download = "Biometric_Report.pdf";
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            
            btn.innerText = "📄 Download Official Report";
            btn.disabled = false;
        } else {
            alert("Error generating PDF: " + (data.error || "Unknown"));
            btn.innerText = "Try Again";
            btn.disabled = false;
        }
    })
    .catch(err => {
        console.error(err);
        alert("Server Error");
        btn.innerText = "Try Again";
        btn.disabled = false;
    });
}

// Chart Configuration (using Chart.js)
let raceChart = null;

function renderChart(raceData) {
    const ctx = document.getElementById('raceChart').getContext('2d');
    
    // Prepare Data
    const labels = Object.keys(raceData);
    const values = Object.values(raceData);

    if (raceChart) raceChart.destroy(); // Destroy old chart if exists

    raceChart = new Chart(ctx, {
        type: 'radar', 
        data: {
            labels: labels,
            datasets: [{
                label: 'Confidence (%)',
                data: values,
                backgroundColor: 'rgba(0, 243, 255, 0.2)',
                borderColor: '#00f3ff',
                pointBackgroundColor: '#fff',
                pointBorderColor: '#00f3ff'
            }]
        },
        options: {
            scales: {
                r: {
                    angleLines: { color: 'rgba(255, 255, 255, 0.1)' },
                    grid: { color: 'rgba(255, 255, 255, 0.1)' },
                    pointLabels: { color: '#e0e0e0' },
                    suggestedMin: 0,
                    suggestedMax: 100
                }
            },
            plugins: {
                legend: { display: false }
            }
        }
    });
}