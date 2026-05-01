const BASE = "http://127.0.0.1:5000";

// Load KPIs
function loadKPIs() {
    fetch(`${BASE}/api/kpis`)
        .then(res => res.json())
        .then(data => {
            console.log("API DATA:", data);

            const p = document.getElementById("products");
            const l = document.getElementById("low");
            const d = document.getElementById("demand");
            const v = document.getElementById("value");

            if (p) p.innerText = data.total_products;
            if (l) l.innerText = data.low_stock;
            if (d) d.innerText = data.avg_demand;
            if (v) v.innerText = data.inventory_value;
        })
        .catch(err => console.error("KPI error:", err));
}

// Load Alerts
function loadAlerts() {
    fetch(`${BASE}/api/alerts`)
        .then(res => res.json())
        .then(data => {
            const ul = document.getElementById("alerts");
            if (!ul) return;

            ul.innerHTML = "";

            data.slice(0, 5).forEach(item => {
                let li = document.createElement("li");
                li.innerText = `${item.product_name} is low in stock`;
                ul.appendChild(li);
            });
        });
}

// Load Supplier Chart
function loadSuppliers() {
    fetch(`${BASE}/api/suppliers`)
        .then(res => res.json())
        .then(data => {
            const ctx = document.getElementById("supplierChart");
            if (!ctx) return;

            new Chart(ctx, {
                type: "bar",
                data: {
                    labels: data.map(x => x.supplier),
                    datasets: [{
                        label: "Stock Quantity",
                        data: data.map(x => x.stock_quantity)
                    }]
                }
            });
        });
}

// Download report
function downloadReport() {
    window.open(`${BASE}/api/report`);
}

// 🔥 FIX: ensure DOM is loaded before running
document.addEventListener("DOMContentLoaded", function () {
    console.log("Page Loaded");

    loadKPIs();
    loadAlerts();
    loadSuppliers();
});