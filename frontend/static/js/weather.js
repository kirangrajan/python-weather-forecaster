async function getForecast() {
    const city = document.getElementById('cityInput').value;
    const resultDiv = document.getElementById('result');
    resultDiv.textContent = 'Loading...';
    try {
        const response = await fetch(`/getforecastByCity?city=${encodeURIComponent(city)}`);
        if (!response.ok) throw new Error('No data');
        const data = await response.json();
        resultDiv.innerHTML = `<b>${data.city}</b>: ${data.temperature_c}°C / ${data.temperature_f}°F<br>${data.description}`;
    } catch (e) {
        resultDiv.textContent = 'Could not fetch forecast.';
    }
}


 async function loadWeatherData() {
            const content = document.getElementById('content');
            content.innerHTML = '<div class="loading">Loading weather data...</div>';
            
            try {
                const response = await fetch('http://127.0.0.1:8000/getWeatherForecast');
                
                if (!response.ok) {
                    throw new Error('Failed to fetch weather data');
                }
                
                const forecasts = await response.json();
                displayWeatherData(forecasts);
                
            } catch (error) {
                content.innerHTML = `
                    <div class="error">
                        <h3>Error Loading Weather Data</h3>
                        <p>Please ensure the FastAPI server is running on http://127.0.0.1:8000</p>
                        <p>Error: ${error.message}</p>
                    </div>
                `;
            }
        }
        
        function displayWeatherData(forecasts) {
            const content = document.getElementById('content');
            
            let gridHTML = `
                <div class="forecast-grid">
                    <div class="grid-header">Date</div>
                    <div class="grid-header">Temperature (°C)</div>
                    <div class="grid-header">Temperature (°F)</div>
                    <div class="grid-header">Summary</div>
            `;
            
            forecasts.forEach(forecast => {
                const summaryClass = forecast.summary.toLowerCase();
                gridHTML += `
                    <div class="forecast-row">
                        <div class="grid-cell">${formatDate(forecast.date)}</div>
                        <div class="grid-cell temperature">${forecast.temperature_c}°C</div>
                        <div class="grid-cell temperature">${forecast.temperature_f}°F</div>
                        <div class="grid-cell"><span class="summary ${summaryClass}">${forecast.summary}</span></div>
                    </div>
                `;
            });
            
            gridHTML += '</div>';
            content.innerHTML = gridHTML;
        }
        
        function formatDate(dateString) {
            const date = new Date(dateString);
            const options = { 
                weekday: 'long', 
                year: 'numeric', 
                month: 'long', 
                day: 'numeric' 
            };
            return date.toLocaleDateString('en-NZ', options);
        }
        
        // Load weather data when page loads
        window.addEventListener('load', loadWeatherData);