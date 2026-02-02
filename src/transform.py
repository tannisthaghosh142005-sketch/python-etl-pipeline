def clean_data(df):
    df = df.dropna(subset=["CustomerID"])
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]
    df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]
    df["InvoiceDate"] = df["InvoiceDate"].astype("datetime64[ns]")
    df = df.drop_duplicates()
    return df
