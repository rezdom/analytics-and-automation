from data_processing import prepare_dataset
from metrics import calculate_metrics
from alerts import generate_alerts
from summary import generate_summary
from write_to_sheets import write_to_google_sheets


if __name__ == "__main__":
    df = prepare_dataset()
    metrics = calculate_metrics(df)
    alerts = generate_alerts(df)
    summary_text = generate_summary(metrics, alerts)

    write_to_google_sheets(df, metrics, alerts, summary_text)

    print("Готово! Отчёт обновлён в Google Sheets.")
