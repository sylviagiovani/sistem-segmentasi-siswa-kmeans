import pandas as pd
from io import BytesIO
from utils.strategi import (
    rekomendasi_strategi,
    penjelasan_strategi
)
from openpyxl.styles import Alignment
from openpyxl.utils import get_column_letter
from openpyxl.styles import Alignment, Font

def export_hasil(df_hasil, interpretasi, rekomendasi_strategi):

    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:

        # ==========================
        # Sheet 1 : Hasil Segmentasi
        # ==========================

        df_export = df_hasil.copy()

        # Menghapus kolom yang hanya digunakan untuk scatter plot
        if "RATA_AKADEMIK" in df_export.columns:
            df_export = df_export.drop(columns=["RATA_AKADEMIK"])

        # Mengubah label cluster menjadi Cluster 1, Cluster 2, Cluster 3
        df_export["CLUSTER"] = df_export["CLUSTER"].apply(
            lambda x: f"Cluster {x+1}"
        )

        df_export.to_excel(
            writer,
            sheet_name="Hasil Segmentasi",
            index=False
        )

        # ==========================
        # Sheet 2 : Strategi Pembelajaran
        # ==========================

        data_strategi = []

        cluster_aktif = sorted(df_hasil["CLUSTER"].unique())

        for cluster, info in interpretasi.items():

            nomor_cluster = int(cluster.split()[-1]) - 1

            if nomor_cluster not in cluster_aktif:
                continue

            strategi = rekomendasi_strategi(
            info["akademik"],
            info["ekstrakurikuler"]
        )
            
            strategi_list = strategi.split("\n")

            isi_strategi = ""

            for i, item in enumerate(strategi_list, start=1):

                isi_strategi += (
                f"{i}. {item}\n"
                f"   Penerapan: {penjelasan_strategi(item)}\n\n"
            )

            data_strategi.append({
            "Cluster": cluster,
            "Karakteristik": info["deskripsi"].replace("**", ""),
            "Strategi Pembelajaran": isi_strategi.strip()
        })

        df_strategi = pd.DataFrame(data_strategi)

        df_strategi.to_excel(
            writer,
            sheet_name="Strategi Pembelajaran",
            index=False
        )

        worksheet = writer.sheets["Strategi Pembelajaran"]

        # Mengatur lebar kolom
        worksheet.column_dimensions["A"].width = 15   # Cluster
        worksheet.column_dimensions["B"].width = 45   # Karakteristik
        worksheet.column_dimensions["C"].width = 80   # Strategi Pembelajaran

        # Wrap text dan rata atas
        for row in worksheet.iter_rows():
            for cell in row:
                cell.alignment = Alignment(
                    wrap_text=True,
                    vertical="top"
                )
        # Header Bold
        for cell in worksheet[1]:
            cell.font = Font(bold=True)

    output.seek(0)

    return output