class Calculator {
    constructor() {
        this.apiBase = 'http://127.0.0.1:8000';
        this.initializeEventListeners();
        this.checkBackendHealth();
    }

    initializeEventListeners() {
        const calculateBtn = document.getElementById('calculateBtn');
        calculateBtn.addEventListener('click', () => this.calculate());

        // 回车键支持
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
            if (!response.ok) throw new Error('后端服务未启动');
            console.log('后端服务连接正常');
        } catch (error) {
            this.showError('无法连接到后端服务，请确保应用程序已正确启动');
        }
    }

    async calculate() {
        const num1 = document.getElementById('num1').value;
        const num2 = document.getElementById('num2').value;

        // 验证输入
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
                throw new Error(data.message || '计算失败');
            }

        } catch (error) {
            this.showError(`计算错误: ${error.message}`);
        } finally {
            this.showLoading(false);
        }
    }

    validateInput(num1, num2) {
        if (num1 === '' || num2 === '') {
            this.showError('请输入两个数字');
            return false;
        }

        if (isNaN(num1) || isNaN(num2)) {
            this.showError('请输入有效的数字');
            return false;
        }

        return true;
    }

    showLoading(show) {
        const button = document.getElementById('calculateBtn');
        if (show) {
            button.innerHTML = '<div class="loading"></div> 计算中...';
            button.disabled = true;
        } else {
            button.textContent = '计算相加结果';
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

// 当页面加载完成后初始化计算器
document.addEventListener('DOMContentLoaded', () => {
    new Calculator();
});
