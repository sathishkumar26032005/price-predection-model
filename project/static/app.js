document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('predictionForm');
    const predictPriceBtn = document.getElementById('predictPriceBtn');
    
    const resultPlaceholder = document.getElementById('resultPlaceholder');
    const priceResultBox = document.getElementById('priceResultBox');
    const priceValue = document.getElementById('priceValue');
    const compareMarketBtn = document.getElementById('compareMarketBtn');
    
    const loadingIndicator = document.getElementById('loadingIndicator');
    const errorMessage = document.getElementById('errorMessage');
    
    // Dynamic Options Data
    let optionsData = { Electric: {}, Fuel: {}, models: [] };

    let bikeInfoMap = {};

    // Fetch Options on load with cache-busting query parameter
    fetch('/options?t=' + new Date().getTime())
        .then(res => res.json())
        .then(data => {
            optionsData = data;
            populateModels();
            buildBikeMap();
            populateAllNames();
            populateAllBrands();
        })
        .catch(err => {
            console.error("Failed to load options", err);
        });

    const typeSelect = document.getElementById('bike_type');
    const brandSelect = document.getElementById('brand');
    const nameSelect = document.getElementById('name');
    const modelSelect = document.getElementById('model');
    const batteryGroup = document.getElementById('batteryGroup');
    const batteryInput = document.getElementById('battery_percentage');

    function populateModels() {
        for (const model of optionsData.models) {
            const opt = document.createElement('option');
            opt.value = model;
            opt.textContent = model;
            modelSelect.appendChild(opt);
        }
    }

    function buildBikeMap() {
        bikeInfoMap = {};
        for (const type of ['Electric', 'Fuel']) {
            if (optionsData[type]) {
                for (const brand in optionsData[type]) {
                    optionsData[type][brand].forEach(name => {
                        bikeInfoMap[name] = { type, brand };
                    });
                }
            }
        }
    }

    function populateAllNames() {
        nameSelect.innerHTML = '<option value="" disabled selected>Select a Name</option>';
        const allNames = Object.keys(bikeInfoMap).sort();
        allNames.forEach(name => {
            const opt = document.createElement('option');
            opt.value = name;
            opt.textContent = name;
            nameSelect.appendChild(opt);
        });
        nameSelect.disabled = false;
    }

    function populateAllBrands() {
        brandSelect.innerHTML = '<option value="" disabled selected>Select a Brand</option>';
        let allBrands = new Set();
        for (const type of ['Electric', 'Fuel']) {
            if (optionsData[type]) {
                Object.keys(optionsData[type]).forEach(b => allBrands.add(b));
            }
        }
        const sortedBrands = Array.from(allBrands).sort();
        sortedBrands.forEach(brand => {
            const opt = document.createElement('option');
            opt.value = brand;
            opt.textContent = brand;
            brandSelect.appendChild(opt);
        });
        brandSelect.disabled = false;
    }

    typeSelect.addEventListener('change', () => {
        const selectedType = typeSelect.value;
        const brands = optionsData[selectedType] || {};
        
        brandSelect.innerHTML = '<option value="" disabled selected>Select a Brand</option>';
        brandSelect.disabled = false;
        
        if (selectedType === 'Electric') {
            batteryGroup.classList.remove('hidden');
            batteryInput.required = true;
        } else {
            batteryGroup.classList.add('hidden');
            batteryInput.required = false;
            batteryInput.value = '';
        }
        
        nameSelect.innerHTML = '<option value="" disabled selected>Select a Name</option>';
        nameSelect.disabled = false;

        for (const brand in brands) {
            const opt = document.createElement('option');
            opt.value = brand;
            opt.textContent = brand;
            brandSelect.appendChild(opt);
        }
        
        // Also repopulate names for this type
        let namesForType = [];
        for (const brand in brands) {
            namesForType.push(...brands[brand]);
        }
        namesForType.sort().forEach(name => {
            const opt = document.createElement('option');
            opt.value = name;
            opt.textContent = name;
            nameSelect.appendChild(opt);
        });
    });

    brandSelect.addEventListener('change', () => {
        const selectedType = typeSelect.value;
        const selectedBrand = brandSelect.value;
        
        // If type is not selected, infer type from brand
        let names = [];
        if (selectedType) {
            names = (optionsData[selectedType] && optionsData[selectedType][selectedBrand]) || [];
        } else {
            // Find names for this brand across both types
            for (const t of ['Electric', 'Fuel']) {
                if (optionsData[t] && optionsData[t][selectedBrand]) {
                    names.push(...optionsData[t][selectedBrand]);
                }
            }
        }
        
        nameSelect.innerHTML = '<option value="" disabled selected>Select a Name</option>';
        nameSelect.disabled = false;

        names.sort().forEach(name => {
            const opt = document.createElement('option');
            opt.value = name;
            opt.textContent = name;
            nameSelect.appendChild(opt);
        });
    });

    nameSelect.addEventListener('change', () => {
        const selectedName = nameSelect.value;
        const info = bikeInfoMap[selectedName];
        if (info) {
            // Auto select type and brand based on the selected name
            typeSelect.value = info.type;
            
            if (info.type === 'Electric') {
                batteryGroup.classList.remove('hidden');
                batteryInput.required = true;
            } else {
                batteryGroup.classList.add('hidden');
                batteryInput.required = false;
                batteryInput.value = '';
            }

            // Ensure brand has the option available
            const brands = optionsData[info.type] || {};
            brandSelect.innerHTML = '<option value="" disabled selected>Select a Brand</option>';
            brandSelect.disabled = false;
            for (const b in brands) {
                const opt = document.createElement('option');
                opt.value = b;
                opt.textContent = b;
                brandSelect.appendChild(opt);
            }
            
            brandSelect.value = info.brand;
        }
    });

    function hideAllResults() {
        resultPlaceholder.classList.add('hidden');
        priceResultBox.classList.add('hidden');
        errorMessage.classList.add('hidden');
    }

    function showLoading() {
        hideAllResults();
        loadingIndicator.classList.remove('hidden');
    }

    function hideLoading() {
        loadingIndicator.classList.add('hidden');
    }

    function showError(message) {
        hideLoading();
        hideAllResults();
        errorMessage.textContent = message;
        errorMessage.classList.remove('hidden');
    }

    function getFormData() {
        if (!form.checkValidity()) {
            form.reportValidity();
            return null;
        }

        return {
            brand: document.getElementById('brand').value,
            name: document.getElementById('name').value,
            model: document.getElementById('model').value,
            running_kilometer: parseFloat(document.getElementById('running_kilometer').value),
            battery_percentage: parseFloat(document.getElementById('battery_percentage').value) || null
        };
    }

    // Format currency to Indian Rupees
    const formatter = new Intl.NumberFormat('en-IN', {
        style: 'currency',
        currency: 'INR',
        maximumFractionDigits: 0
    });

    predictPriceBtn.addEventListener('click', async () => {
        const data = getFormData();
        if (!data) return;

        showLoading();

        try {
            const response = await fetch('/predict_price', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || 'Failed to predict price');
            }

            const result = await response.json();
            hideLoading();
            
            // Format to IN currency
            priceValue.textContent = formatter.format(result.predicted_price);
            priceResultBox.classList.remove('hidden');

            // Set up Compare Market Price URL
            const searchQuery = encodeURIComponent(`used ${data.brand} ${data.name} ${data.model} second hand price`);
            compareMarketBtn.href = `https://www.google.com/search?q=${searchQuery}`;

            // Add animation class
            priceValue.classList.remove('animate-pop');
            void priceValue.offsetWidth; // Trigger reflow
            priceValue.classList.add('animate-pop');

        } catch (error) {
            showError(`Error: ${error.message}`);
        }
    });


    // Add custom keyframe for value popping
    const style = document.createElement('style');
    style.innerHTML = `
        @keyframes pop {
            0% { transform: scale(0.8); opacity: 0; }
            50% { transform: scale(1.1); }
            100% { transform: scale(1); opacity: 1; }
        }
        .animate-pop {
            animation: pop 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
        }
    `;
    document.head.appendChild(style);
});
