import pandas as pd
import sqlite3
from analytics import compute_summaries
from openpyxl import load_workbook
from openpyxl.chart import BarChart, LineChart, Reference, PieChart
from openpyxl.styles import Font


def generate_excel_report(db_path: str, output_path: str):
    summaries = compute_summaries(db_path)
    with sqlite3.connect(db_path) as conn:
        
        products_df = pd.read_sql("SELECT * FROM Products", conn)
        customers_df = pd.read_sql("SELECT * FROM Customers", conn)
        sales_df = pd.read_sql("SELECT * FROM Sales", conn)

    #this will write data to Excel
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        products_df.to_excel(writer, sheet_name="Products", index=False)
        customers_df.to_excel(writer, sheet_name="Customers", index=False)
        sales_df.to_excel(writer, sheet_name="Sales", index=False)

        for sheet_name, df in summaries.items():
            df.to_excel(writer, sheet_name=sheet_name[:31], index=False)

    wb = load_workbook(output_path)

    if "Revenue per Product" in wb.sheetnames:
        ws = wb["Revenue per Product"]
        max_row = ws.max_row
        chart = BarChart()
        chart.title = "Revenue per Product"
        chart.y_axis.title = "Revenue"
        chart.x_axis.title = "Product"

        data = Reference(ws, min_col=3, min_row=1, max_row=max_row)
        categories = Reference(ws, min_col=2, min_row=2, max_row=max_row)
        chart.add_data(data, titles_from_data=True)
        chart.set_categories(categories)
        ws.add_chart(chart, "E2")

    if "Monthly Trends" in wb.sheetnames:
        ws = wb["Monthly Trends"]
        max_row = ws.max_row
        chart = LineChart()
        chart.title = "Monthly Revenue Trends"
        chart.y_axis.title = "Revenue"
        chart.x_axis.title = "Month"
        chart.marker = True

        data = Reference(ws, min_col=2, min_row=1, max_row=max_row)
        categories = Reference(ws, min_col=1, min_row=2, max_row=max_row)
        chart.add_data(data, titles_from_data=True)
        chart.set_categories(categories)
        chart.width = 12
        chart.height = 7
        ws.add_chart(chart, "F5")

    
    if "Top Customers" in wb.sheetnames:
        ws = wb["Top Customers"]
        max_row = ws.max_row
        chart = BarChart()
        chart.title = "Top 5 Customers by Revenue"
        chart.y_axis.title = "Revenue"
        chart.x_axis.title = "Customer"

        data = Reference(ws, min_col=3, min_row=1, max_row=max_row)
        categories = Reference(ws, min_col=2, min_row=2, max_row=max_row)
        chart.add_data(data, titles_from_data=True)
        chart.set_categories(categories)
        ws.add_chart(chart, "E2")

    
    for sheet in wb.worksheets:
        for cell in sheet[1]:
            cell.font = Font(bold=True)
        for col in sheet.columns:
            max_length = 0
            col_letter = col[0].column_letter
            for cell in col:
                try:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except:
                    pass
            sheet.column_dimensions[col_letter].width = max_length + 2

    wb.save(output_path)


if __name__ == "__main__":
    generate_excel_report("sales.db", "sales_report.xlsx")
