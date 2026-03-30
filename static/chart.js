// static/chart.js

const chartCtx = document.getElementById('lineChart').getContext('2d');
let chart;

function updateCards(latest) {
  const { pH, tds, turbidity } = latest;

  document.getElementById('phValue').textContent = pH;
  document.getElementById('tdsValue').textContent = tds;
  document.getElementById('turbidityValue').textContent = turbidity;

  // Apply color-coded classes
  document.getElementById('phCard').className = 'card ' + ((pH < 6.5 || pH > 8.5) ? 'warning' : 'safe');
  document.getElementById('tdsCard').className = 'card ' + (tds > 500 ? 'warning' : 'safe');
  document.getElementById('turbidityCard').className = 'card ' + (turbidity > 30 ? 'warning' : 'safe');
}

function updateTable(data) {
  const tableBody = document.getElementById('dataTable');
  tableBody.innerHTML = '';
  data.slice().reverse().forEach(entry => {
    const row = `<tr>
      <td>${entry.timestamp}</td>
      <td>${entry.pH}</td>
      <td>${entry.tds}</td>
      <td>${entry.turbidity}</td>
    </tr>`;
    tableBody.innerHTML += row;
  });
}

function drawChart(data) {
  const labels = data.map(d => d.timestamp);
  const pHData = data.map(d => d.pH);
  const tdsData = data.map(d => d.tds);
  const turbData = data.map(d => d.turbidity);

  if (chart) chart.destroy();

  chart = new Chart(chartCtx, {
    type: 'line',
    data: {
      labels,
      datasets: [
        {
          label: 'pH',
          data: pHData,
          borderColor: '#4caf50',
          tension: 0.3,
        },
        {
          label: 'TDS (ppm)',
          data: tdsData,
          borderColor: '#2196f3',
          tension: 0.3,
        },
        {
          label: 'Turbidity (NTU)',
          data: turbData,
          borderColor: '#f44336',
          tension: 0.3,
        },
      ]
    },
    options: {
      responsive: true,
      scales: {
        y: {
          beginAtZero: true
        }
      }
    }
  });
}

async function fetchData() {
  try {
    const res = await fetch('/get-data');
    const data = await res.json();

    if (data.length) {
      drawChart(data);
      updateCards(data[data.length - 1]);
      updateTable(data);
    }
  } catch (e) {
    console.error('Failed to fetch data:', e);
  }
}

fetchData();
setInterval(fetchData, 10000); // refresh every 10 sec
