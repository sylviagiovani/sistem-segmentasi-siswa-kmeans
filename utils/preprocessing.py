import pandas as pd
from sklearn.preprocessing import StandardScaler

def convert_extracurricular(df):
    """
    Mengubah nilai ekstrakurikuler dari huruf menjadi angka.
    """

    mapping = {
        "A": 3,
        "B": 2,
        "C": 1,
    }

    df = df.copy()

    df["EKSTRAKULIKULER"] = (
        df["EKSTRAKULIKULER"]
        .astype(str)
        .str.upper()
        .map(mapping)
    )

    return df

def zscore_normalization(df):
    """
    Melakukan normalisasi Z-Score pada variabel yang digunakan
    untuk proses clustering.
    """

    fitur = [
        "MATEMATIKA",
        "B.INDONESIA",
        "IPA",
        "EKSTRAKULIKULER"
    ]

    scaler = StandardScaler()

    df_normalisasi = df.copy()

    df_normalisasi[fitur] = scaler.fit_transform(df_normalisasi[fitur])

    return df_normalisasi