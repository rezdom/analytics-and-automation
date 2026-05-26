def generate_summary(metrics, alerts):
    summary_lines = []

    summary_lines.append("📊 Итоговый отчёт за период\n")
    summary_lines.append(f"• Общая выручка: {metrics['total_revenue']:,}".replace(",", " "))
    summary_lines.append(f"• Количество продаж: {metrics['total_units_sold']:,}".replace(",", " "))

    top = metrics["top_products"].iloc[0]
    summary_lines.append(f"• Топ‑товар: {top['название_товара']} (выручка {top['выручка']:,})".replace(",", " "))

    summary_lines.append("\n🛑 Проблемные позиции:")

    if not metrics["high_return_rate"].empty:
        summary_lines.append("• Высокий процент возвратов:")
        for _, row in metrics["high_return_rate"].iterrows():
            summary_lines.append(
                f"  - {row['название_товара']} ({row['процент_возвратов']:.1%})"
            )

    if not metrics["low_sales"].empty:
        summary_lines.append("• Низкие продажи:")
        for _, row in metrics["low_sales"].iterrows():
            summary_lines.append(
                f"  - {row['название_товара']} ({row['продано_штук']} шт.)"
            )

    if not metrics["anomalies_low"].empty:
        summary_lines.append("• Аномально низкие продажи:")
        for _, row in metrics["anomalies_low"].iterrows():
            summary_lines.append(
                f"  - {row['название_товара']} (ratio={row['sales_ratio']:.2f})"
            )

    if not metrics["anomalies_high"].empty:
        summary_lines.append("• Аномально высокие продажи:")
        for _, row in metrics["anomalies_high"].iterrows():
            summary_lines.append(
                f"  - {row['название_товара']} (ratio={row['sales_ratio']:.2f})"
            )

    summary_lines.append("\n⚠️ Алерты:")

    for alert_name, table in alerts.items():
        if not table.empty:
            summary_lines.append(f"• {alert_name}: {len(table)} позиций")

    return "\n".join(summary_lines)
