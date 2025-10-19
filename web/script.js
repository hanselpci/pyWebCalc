class Calculator {
    constructor() {
        this.apiBase = 'http://127.0.0.1:8000';
        this.initializeEventListeners();
        this.checkBackendHealth();
    }

    initializeEventListeners() {
        const calculateBtn = document.getElementById('calculateBtn');
        calculateBtn.addEventListener('click', () => this.calculate());

    // Support Enter key
        document.getElementById('num1').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.calculate();
        });

        document.getElementById('num2').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.calculate();
        });
    }

    async checkBackendHealth() {
        try {
            const response = await fetch(`${this.apiBase}/api/health`);
            if (!response.ok) throw new Error('Backend service is not running');
            console.log('Backend service is reachable');
        } catch (error) {
            this.showError('Unable to connect to backend service. Please ensure the application is started correctly');
        }
    }

    async calculate() {
        const num1 = document.getElementById('num1').value;
        const num2 = document.getElementById('num2').value;

    // Validate input
        if (!this.validateInput(num1, num2)) {
            return;
        }

        this.showLoading(true);
        this.hideError();
        this.hideResult();

        try {
            const response = await fetch(`${this.apiBase}/api/add`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    num1: parseFloat(num1),
                    num2: parseFloat(num2)
                })
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();

            if (data.status === 'success') {
                this.showResult(data);
            } else {
                throw new Error(data.message || 'Calculation failed');
            }

        } catch (error) {
            this.showError(`Calculation error: ${error.message}`);
        } finally {
            this.showLoading(false);
        }
    }

    validateInput(num1, num2) {
        if (num1 === '' || num2 === '') {
            this.showError('Please enter two numbers');
            return false;
        }

        if (isNaN(num1) || isNaN(num2)) {
            this.showError('Please enter valid numbers');
            return false;
        }

        return true;
    }

    showLoading(show) {
        const button = document.getElementById('calculateBtn');
        if (show) {
            button.innerHTML = '<div class="loading"></div> Calculating...';
            button.disabled = true;
        } else {
            button.textContent = 'Calculate Sum';
            button.disabled = false;
        }
    }

    showResult(data) {
        const resultElement = document.getElementById('result');
        const calculationElement = document.getElementById('calculation');
        const resultValueElement = document.getElementById('resultValue');

        calculationElement.textContent = data.operation + ' =';
        resultValueElement.textContent = data.result;

        resultElement.classList.remove('hidden');
    }

    hideResult() {
        document.getElementById('result').classList.add('hidden');
    }

    showError(message) {
        const errorElement = document.getElementById('error');
        const errorMessageElement = document.getElementById('errorMessage');

        errorMessageElement.textContent = message;
        errorElement.classList.remove('hidden');
    }

    hideError() {
        document.getElementById('error').classList.add('hidden');
    }
}

// Initialize calculator when the page has loaded
document.addEventListener('DOMContentLoaded', () => {
    new Calculator();
});
