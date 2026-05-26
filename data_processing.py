import pandas as pd
import os

def load_data(data_dir="data"):
    sales_path = os.path.join(data_dir, "sales.csv")
    returns_path = os.path.join(data_dir, "returns.csv")
    stock_path = os.path.join(data_dir, "stock.csv")

    sales = pd.read_csv(sales_path)
    returns = pd.read_csv(returns_path)
    stock = pd.read_csv(stock_path)

    sales.columns = sales.columns.str.lower()
    returns.columns = returns.columns.str.lower()
    stock.columns = stock.columns.str.lower()

    return sales, returns, stock

def prepare_dataset():
    sales, returns, stock = load_data()

    sales_agg = sales.groupby("sku").agg({
        "название_товара": "first",
        "категория": "first",
        "продано_штук": "sum",
        "выручка": "sum"
    }).reset_index()

    returns_agg = returns.groupby("sku")["количество_возвратов"].sum().reset_index()

    df = sales_agg.merge(returns_agg, on="sku", how="left")

    df = df.merge(stock, on="sku", how="left")

    df["количество_возвратов"] = df["количество_возвратов"].fillna(0)

    df["процент_возвратов"] = df["количество_возвратов"] / df["продано_штук"]

    category_avg = df.groupby("категория")["продано_штук"].mean().rename("avg_cat_sales")
    df = df.merge(category_avg, on="категория", how="left")

    df["sales_ratio"] = df["продано_штук"] / df["avg_cat_sales"]

    return df
