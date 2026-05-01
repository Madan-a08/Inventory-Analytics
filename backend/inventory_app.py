from flask import Flask, jsonify, send_file
import pandas as pd
from fpdf import FPDF
import os
from flask_cors import CORS

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = Flask(__name__)
CORS(app)
file_path = os.path.join(os.path.dirname(__file__), "../data/inventory_data.csv")
df = pd.read_csv(file_path)

# ================= KPI =================
@app.route('/api/kpis')
def kpis():
    total_products = len(df)
    low_stock = len(df[df['stock_quantity'] < df['reorder_level']])
    avg_demand = df['monthly_demand'].mean()
    inventory_value = (df['stock_quantity'] * df['price']).sum()

    return jsonify({
    "total_products": int(total_products),
    "low_stock": int(low_stock),
    "avg_demand": float(round(avg_demand, 2)),
    "inventory_value": float(round(inventory_value, 2))
})

# ================= Supplier Chart =================
@app.route('/api/suppliers')
def suppliers():
    data = df.groupby('supplier')['stock_quantity'].sum().reset_index()
    return jsonify(data.to_dict(orient='records'))

# ================= Demand vs Stock =================
@app.route('/api/demand_stock')
def demand_stock():
    return jsonify(df[['product_name', 'stock_quantity', 'monthly_demand']].to_dict(orient='records'))

# ================= Alerts =================
@app.route('/api/alerts')
def alerts():
    alert_df = df[df['stock_quantity'] < df['reorder_level']]
    return jsonify(alert_df.to_dict(orient='records'))

# ================= REPORT =================
@app.route('/api/report')
def report():
    reports_dir = os.path.join(os.path.dirname(__file__), "../reports")
    os.makedirs(reports_dir, exist_ok=True)

    chart_path = os.path.join(reports_dir, "chart.png")

    top = df.groupby('category')['stock_quantity'].sum()

    plt.figure()
    top.plot(kind='bar')
    plt.title("Stock by Category")
    plt.savefig(chart_path)
    plt.close()

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Inventory Health Report", ln=True)

    pdf.set_font("Arial", size=10)
    pdf.cell(0, 8, f"Total Products: {len(df)}", ln=True)
    pdf.cell(0, 8, f"Low Stock Items: {len(df[df['stock_quantity'] < df['reorder_level']])}", ln=True)

    pdf.ln(5)
    pdf.image(chart_path, w=180)

    file_path = os.path.join(reports_dir, "inventory_report.pdf")
    pdf.output(file_path)

    return send_file(file_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)