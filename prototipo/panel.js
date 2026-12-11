"use strict";

const normal = [4, 3, 3, 3, 4, 5, 10, 28, 62, 85, 72, 81, 92, 75, 58, 61, 64, 51, 35, 29, 21, 12, 7, 5];
const leak = normal.map((flow, hour) => hour >= 1 && hour <= 4 ? 32 + hour : flow);
const threshold = 20;
const overnightEnd = 6;
const requiredIntervals = 3;
const scenario = document.getElementById("scenario");
const chart = document.getElementById("chart");
const table = document.getElementById("readings");
const status = document.getElementById("status");

function alertIntervals(readings) {
  let consecutive = 0;
  for (let hour = 0; hour < overnightEnd; hour++) {
    consecutive = readings[hour] > threshold ? consecutive + 1 : 0;
    if (consecutive === requiredIntervals) {
      return Array.from({ length: requiredIntervals }, (_, index) => hour - requiredIntervals + 1 + index);
    }
  }
  return [];
}

function formatHour(hour) {
  return String(hour).padStart(2, "0") + ":00";
}

function render() {
  const readings = scenario.value === "leak" ? leak : normal;
  const alert = alertIntervals(readings);
  const hasAlert = alert.length > 0;
  const total = readings.reduce((sum, flow) => sum + flow, 0);

  document.getElementById("total").textContent = total + " L";
  document.getElementById("peak").textContent = Math.max(...readings) + " L/h";
  document.getElementById("alerts").textContent = hasAlert ? "1" : "0";
  status.classList.toggle("warning", hasAlert);
  status.textContent = hasAlert
    ? "Alerta: posible fuga en el intervalo de las " + formatHour(alert.at(-1)) + ". Requiere revisión de mantenimiento."
    : "Sin alertas para este escenario.";

  chart.replaceChildren();
  table.replaceChildren();
  for (const [hour, flow] of readings.entries()) {
    const bar = document.createElement("div");
    bar.className = alert.includes(hour) ? "bar alert" : "bar";
    bar.style.height = flow + "%";
    chart.append(bar);

    const row = table.insertRow();
    row.insertCell().textContent = formatHour(hour);
    row.insertCell().textContent = flow;
  }
}

scenario.addEventListener("change", render);
render();
