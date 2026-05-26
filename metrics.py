import pandas as pd
import numpy as np

import pandas as pd

def calculate_metrics(df):
    metrics = {}

    metrics["total_revenue"] = df["выручка"].sum()

    metrics["total_units_sold"] = df["продано_штук"].sum()

    metrics["top_products"] = (
        df.sort_values("выручка", ascending=False)
          [["sku", "название_товара", "выручка"]]
          .head(5)
    )

    metrics["high_return_rate"] = df[df["процент_возвратов"] > 0.2][
        ["sku", "название_товара", "процент_возвратов"]
    ]

    low_sales_threshold = df["продано_штук"].quantile(0.2)
    metrics["low_sales"] = df[df["продано_штук"] < low_sales_threshold][
        ["sku", "название_товара", "продано_штук"]
    ]

    metrics["anomalies_low"] = df[df["sales_ratio"] < 0.7][
        ["sku", "название_товара", "продано_штук", "avg_cat_sales", "sales_ratio"]
    ]

    metrics["anomalies_high"] = df[df["sales_ratio"] > 1.3][
        ["sku", "название_товара", "продано_штук", "avg_cat_sales", "sales_ratio"]
    ]

    return metrics