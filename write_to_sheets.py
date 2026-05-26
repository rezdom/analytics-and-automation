import gspread
from google_api import connect_to_sheet

def write_dataframe(worksheet, df):
    worksheet.clear()
    worksheet.update([df.columns.values.tolist()] + df.values.tolist())

def write_summary(worksheet, summary_text):
    worksheet.clear()
    lines = summary_text.split("\n")
    data = [[line] for line in lines]
    worksheet.update(data)

def write_to_google_sheets(df, metrics, alerts, summary_text, sheet_name="Product Report"):
    sheet = connect_to_sheet(sheet_name)

    try:
        metrics_ws = sheet.worksheet("metrics")
    except:
        metrics_ws = sheet.add_worksheet("metrics", rows=100, cols=20)

    metrics_df = metrics["top_products"]
    write_dataframe(metrics_ws, metrics_df)

    try:
        alerts_ws = sheet.worksheet("alerts")
    except:
        alerts_ws = sheet.add_worksheet("alerts", rows=200, cols=20)

    alerts_ws.clear()
    row = 1
    for name, table in alerts.items():
        alerts_ws.update_cell(row, 1, f"{name}")
        row += 1
        if not table.empty:
            alerts_ws.update(f"A{row}", [table.columns.tolist()] + table.values.tolist())
            row += len(table) + 2
        else:
            alerts_ws.update_cell(row, 1, "Нет данных")
            row += 2

    try:
        summary_ws = sheet.worksheet("summary")
    except:
        summary_ws = sheet.add_worksheet("summary", rows=200, cols=5)

    write_summary(summary_ws, summary_text)

    for ws in sheet.worksheets():
        values = ws.get_all_values()
        if len(values) == 0 or (len(values) == 1 and values[0] == []):
            sheet.del_worksheet(ws)
