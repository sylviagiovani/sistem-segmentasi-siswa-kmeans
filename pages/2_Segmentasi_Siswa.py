import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.preprocessing import (
    convert_extracurricular,
    zscore_normalization
)
from utils.clustering import( 
    hitung_elbow,
    proses_kmeans
)
from utils.interpretasi import interpretasi_cluster
from utils.strategi import rekomendasi_strategi
from utils.export_excel import export_hasil


st.title("📂 Segmentasi Siswa")

st.markdown("## Upload Data Siswa")

uploaded_file = st.file_uploader(
    "Pilih file Excel (.xlsx)",
    type=["xlsx"]
)

# Jika upload file baru
if uploaded_file is not None:

    df = pd.read_excel(uploaded_file)
    st.session_state["df"] = df

# Jika data sudah pernah diupload
elif "df" in st.session_state:

    df = st.session_state["df"]

# Jika belum ada data sama sekali
else:

    st.info("Silakan upload file Excel terlebih dahulu.")
    st.stop()


# ==================================================
# Mulai proses data
# ==================================================

df.columns = df.columns.str.strip().str.upper()

jumlah_awal = len(df)

# Menghapus data kosong
df = df.dropna(subset=[
    "MATEMATIKA",
    "B.INDONESIA",
    "IPA",
    "EKSTRAKULIKULER"
])

jumlah_akhir = len(df)

st.success("✅ Data berhasil diunggah")

st.info(
    f"Sebanyak {jumlah_awal - jumlah_akhir} data tidak diproses karena memiliki nilai kosong."
)

st.markdown("### 📋 Hasil Validasi Data")

col1, col2 = st.columns(2)

st.markdown("---")
with col1:
    st.metric(
        label="Jumlah Data Awal",
        value=f"{jumlah_awal} Siswa"
    )

with col2:
    st.metric(
        label="Data Siap Diproses",
        value=f"{jumlah_akhir} Siswa"
    )

required_columns = [
    "NAMA",
    "KELAS",
    "MATEMATIKA",
    "B.INDONESIA",
    "IPA",
    "EKSTRAKULIKULER"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(
        f"Kolom berikut tidak ditemukan: {', '.join(missing_columns)}"
    )
    st.stop()

st.markdown("### Preview Data Siap Diproses")
# Salin data untuk ditampilkan
df_preview = df.copy()

# Tambahkan kolom hasil konversi
mapping = {
    "A": 3,
    "B": 2,
    "C": 1
}

df_preview["HASIL KONVERSI"] = (
    df_preview["EKSTRAKULIKULER"]
    .astype(str)
    .str.upper()
    .map(mapping)
)

st.dataframe(df_preview, hide_index=True, use_container_width=True)

st.markdown("---")
# Data untuk proses selanjutnya tetap dikonversi
df = convert_extracurricular(df)

with st.expander("📊 Lihat Hasil Normalisasi Z-Score"):
      
    st.write(
        "Data berikut merupakan hasil normalisasi menggunakan metode Z-Score yang digunakan sebagai masukan pada proses K-Means Clustering."
    )

    df_normalisasi = zscore_normalization(df)
    st.dataframe(df_normalisasi, hide_index=True, use_container_width=True)

st.markdown("---")

st.subheader("📈 Elbow Method")

if st.button("Tampilkan Grafik Elbow"):
        fitur = [
            "MATEMATIKA",
            "B.INDONESIA",
            "IPA",
            "EKSTRAKULIKULER"
        ]

        inertia = hitung_elbow(df_normalisasi[fitur])

        st.session_state["inertia"] = inertia
        st.session_state["elbow_selesai"] = True

if "inertia" in st.session_state:

        inertia = st.session_state["inertia"]

        fig, ax = plt.subplots(figsize=(7,4))

        ax.plot(
            range(1,11),
            inertia,
            marker="o",
            linewidth=2
        )

        ax.set_xticks(range(1,11))

        ax.set_xlabel("Jumlah Cluster (K)")
        ax.set_ylabel("Inertia")
        ax.set_title("Grafik Elbow Method")
        ax.grid(True, linestyle="--", alpha=0.5)

        st.success("Perhitungan Elbow Method berhasil.")

        col1, col2, col3 = st.columns([1, 3, 1])

        with col2:
            st.pyplot(fig)

        st.info("""
### 🎯 Jumlah Cluster Optimal

Berdasarkan hasil analisis **Elbow Method**,
jumlah cluster optimal adalah **3 cluster**.
""")    

st.markdown("---")
if st.session_state.get("elbow_selesai", False):
        if st.button("🚀 Proses Segmentasi"):

            fitur = [
                "MATEMATIKA",
                "B.INDONESIA",
                "IPA",
                "EKSTRAKULIKULER"
            ]

            JUMLAH_CLUSTER = 3
            with st.spinner("Sedang melakukan proses K-Means..."):

                label_cluster, centroid = proses_kmeans(
                    df_normalisasi[fitur],
                    JUMLAH_CLUSTER
                )

            hasil = df.copy()
            hasil["CLUSTER"] = label_cluster

            # ==========================
            # Rata-rata Akademik
            # ==========================

            hasil["RATA_AKADEMIK"] = (
                hasil["MATEMATIKA"] +
                hasil["B.INDONESIA"] +
                hasil["IPA"]
            ) / 3

            centroid_df = pd.DataFrame(
                centroid,
                columns=fitur,
                index=[
                    "Cluster 1",
                    "Cluster 2",
                    "Cluster 3"
                ]
            )
            jumlah_cluster = hasil["CLUSTER"].value_counts().sort_index()

            jumlah_cluster.index = [
                f"Cluster {i+1}"
                for i in jumlah_cluster.index
            ]

            # Simpan ke session_state
            st.session_state["hasil_segmentasi"] = hasil
            st.session_state["centroid_df"] = centroid_df
            st.session_state["jumlah_cluster"] = jumlah_cluster

        # ======================================
        # TAMPILKAN HASIL JIKA SUDAH ADA
        # ======================================

        if "hasil_segmentasi" in st.session_state:

            hasil = st.session_state["hasil_segmentasi"]
            centroid_df = st.session_state["centroid_df"]
            
            # ==========================
            # Filter Kelas
            # ==========================

            daftar_kelas = ["Semua Kelas"] + sorted(
                hasil["KELAS"].unique().tolist()
            )

            kelas_dipilih = st.selectbox(
                "Pilih Kelas",
                daftar_kelas
            )

            st.session_state["kelas_dipilih"] = kelas_dipilih

            # ==========================
            # Filter berdasarkan kelas
            # ==========================

            if kelas_dipilih == "Semua Kelas":
                hasil_filter = hasil.copy()
            else:
                hasil_filter = hasil[
                    hasil["KELAS"] == kelas_dipilih
                ].copy()

            # Simpan hasil filter
            st.session_state["hasil_filter"] = hasil_filter

            jumlah_cluster = (
                hasil_filter["CLUSTER"]
                .value_counts()
                .reindex(range(3), fill_value=0)
                .sort_index()
            )

            jumlah_cluster.index = [
                f"Cluster {i+1}"
                for i in jumlah_cluster.index
            ]

            st.markdown("---")
            st.subheader("📍 Nilai Centroid")

            st.dataframe(
                centroid_df,
                use_container_width=True
            )

            st.success("""
            ✅ Segmentasi siswa berhasil dilakukan.

            Data telah berhasil dikelompokkan menjadi **3 cluster**
            berdasarkan karakteristik akademik dan non-akademik.
            """)

            st.markdown("---")
            
            
            st.subheader("📋 Hasil Segmentasi")

            

            # ==========================
            # Mengubah label cluster
            # ==========================

            hasil_tampil = hasil_filter.copy()

            hasil_tampil["CLUSTER"] = hasil_tampil["CLUSTER"].apply(
                lambda x: f"Cluster {x+1}"
            )

            st.dataframe(
                hasil_tampil.drop(columns=["RATA_AKADEMIK"]),
                hide_index=True,
                use_container_width=True
            )    

            st.markdown("---")
            st.subheader("📈 Scatter Plot Hasil Clustering")

            fig_scatter, ax = plt.subplots(figsize=(8, 6))

            warna_cluster = [
                "tab:blue",
                "tab:orange",
                "tab:green"
            ]

            # ==========================
            # Menampilkan titik siswa
            # ==========================
            for i in sorted(hasil["CLUSTER"].unique()):

                cluster_data = hasil_filter[
                     hasil_filter["CLUSTER"] == i]

                ax.scatter(
                cluster_data["RATA_AKADEMIK"],
                cluster_data["EKSTRAKULIKULER"],
                s=90,
                alpha=0.8,
                color=warna_cluster[i],
                edgecolors="black",
                linewidth=0.5,
                label=f"Cluster {i+1}"
            )

            # ==========================
            # Menampilkan centroid
            # ==========================
            for i in sorted(hasil["CLUSTER"].unique()):

                cluster_data = hasil[hasil["CLUSTER"] == i]

                x_centroid = cluster_data["RATA_AKADEMIK"].mean()
                y_centroid = cluster_data["EKSTRAKULIKULER"].mean()

                ax.scatter(
                    x_centroid,
                    y_centroid,
                    marker="X",
                    s=250,
                    color="red",
                    edgecolors="black",
                    linewidth=1.5,
                    label="Centroid" if i == 0 else ""
                )

            ax.set_title("Scatter Plot Hasil Clustering")
            ax.set_xlabel("Rata-rata Akademik")
            ax.set_ylabel("Nilai Ekstrakurikuler")

            ax.grid(True, linestyle="--", alpha=0.4)

            ax.legend()

            col1, col2, col3 = st.columns([1,4,1])

            with col2:
                st.pyplot(fig_scatter, use_container_width=True)   

            # ==========================
            # Grafik Distribusi Cluster
            # ==========================
            st.markdown("---")
            st.subheader("📈 Distribusi Jumlah Siswa Tiap Cluster")

            fig2, ax2 = plt.subplots(figsize=(7, 4.5))

            bars = ax2.bar(
                jumlah_cluster.index,
                jumlah_cluster.values,
                width=0.55
            )

            # Judul
            ax2.set_title(
                "Distribusi Jumlah Siswa Tiap Cluster",
                fontsize=15,
                fontweight="bold"
            )

            # Label sumbu
            ax2.set_xlabel("")
            ax2.set_ylabel("Jumlah Siswa")
    
            # Grid horizontal
            ax2.grid(
                axis="y",
                linestyle="--",
                linewidth=0.7,
                alpha=0.4
            )

            ax2.spines["top"].set_visible(False)
            ax2.spines["right"].set_visible(False)

            # Memberi angka di atas batang
            for bar in bars:

                tinggi = bar.get_height()

                ax2.text(
                    bar.get_x() + bar.get_width()/2,
                    tinggi + 1,
                    f"{int(tinggi)}",
                    ha="center",
                    va="bottom",
                    fontsize=10,
                    fontweight="bold"
                )

            # Memberi ruang di atas batang
            ax2.set_ylim(
                0,
                max(jumlah_cluster.values) + 20
            )

            plt.tight_layout()

            # Menampilkan grafik di tengah halaman
            col1, col2, col3 = st.columns([1, 4, 1])
    
            with col2:
                st.pyplot(fig2, use_container_width=True)
            
            st.markdown("---")
            st.subheader("📝 Interpretasi Cluster")

            interpretasi = interpretasi_cluster(centroid_df)
            # Cluster yang muncul pada hasil filter
            cluster_aktif = sorted(hasil_filter["CLUSTER"].unique())

            for cluster, data in interpretasi.items():

                nomor_cluster = int(str(cluster).split()[-1]) - 1

                if nomor_cluster not in cluster_aktif:
                    continue
                st.success(
                     f"""
            ### {cluster}

            **Karakteristik**

            {data["deskripsi"]}
            """
                )

            st.markdown("---")

            excel_file = export_hasil(
                hasil_filter,
                interpretasi,
                rekomendasi_strategi
            )

            st.download_button(
                label="📥 Download Hasil Segmentasi",
                data=excel_file,
                file_name="Hasil_Segmentasi_dan_Strategi.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )