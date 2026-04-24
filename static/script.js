document.getElementById('food-form').addEventListener('submit', async function(e) {
    e.preventDefault();

    const food = document.getElementById('food').value;
    const goal = document.getElementById('goal').value;
    const budget = document.getElementById('budget').value;
    const diet = document.getElementById('diet').value;

    const submitBtn = document.getElementById('submit-btn');
    const loading = document.getElementById('loading');
    const errorMsg = document.getElementById('error-message');
    const warningMsg = document.getElementById('warning-message');
    const resultSection = document.getElementById('result-section');

    // UI Reset
    errorMsg.classList.add('hidden');
    warningMsg.classList.add('hidden');
    resultSection.classList.add('hidden');
    loading.classList.remove('hidden');
    submitBtn.disabled = true;

    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ food, goal, budget, diet })
        });

        const jsonRes = await response.json();

        if (!response.ok) {
            errorMsg.textContent = jsonRes.error || 'An error occurred during analysis.';
            errorMsg.classList.remove('hidden');
        }

        if (jsonRes.data) {
            if (jsonRes.data.warning) {
                warningMsg.textContent = jsonRes.data.warning;
                warningMsg.classList.remove('hidden');
            }
            displayResults(jsonRes.data);
            resultSection.classList.remove('hidden');
        }
    } catch (err) {
        errorMsg.textContent = 'Failed to connect to the server. Please try again.';
        errorMsg.classList.remove('hidden');
    } finally {
        loading.classList.add('hidden');
        submitBtn.disabled = false;
    }
});

function displayResults(data) {
    document.getElementById('res-score').textContent = data.health_score || 'N/A';
    document.getElementById('res-cal').textContent = data.calories || 'N/A';
    
    const prosList = document.getElementById('res-pros');
    prosList.innerHTML = '';
    (data.pros || []).forEach(pro => {
        const li = document.createElement('li');
        li.textContent = pro;
        prosList.appendChild(li);
    });

    const consList = document.getElementById('res-cons');
    consList.innerHTML = '';
    (data.cons || []).forEach(con => {
        const li = document.createElement('li');
        li.textContent = con;
        consList.appendChild(li);
    });

    document.getElementById('res-alt').textContent = data.alternative || 'N/A';
    document.getElementById('res-budget').textContent = data.budget_option || 'N/A';
    document.getElementById('res-tip').textContent = data.tip || 'N/A';
}
