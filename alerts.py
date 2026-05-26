import pandas as pd

def generate_alerts(df):
    alerts = {}

    alerts["high_return_rate"] = df[df["процент_возвратов"] > 0.2][
        ["sku", "название_товара", "процент_возвратов"]
    ]

    alerts["no_sales"] = df[df["продано_штук"] == 0][
        ["sku", "название_товара", "продано_штук"]
    ]

    alerts["low_stock"] = df[df["остаток"] < 20][
        ["sku", "название_товара", "остаток"]
    ]

    alerts["anomalies_low"] = df[df["sales_ratio"] < 0.7][
        ["sku", "название_товара", "продано_штук", "avg_cat_sales", "sales_ratio"]
    ]

    alerts["anomalies_high"] = df[df["sales_ratio"] > 1.3][
        ["sku", "название_товара", "продано_штук", "avg_cat_sales", "sales_ratio"]
    ]

    alerts["returns_more_than_sales"] = df[df["количество_возвратов"] > df["продано_штук"]][
        ["sku", "название_товара", "продано_штук", "количество_возвратов"]
    ]

    return alerts
