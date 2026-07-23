import streamlit as st
from utils.interpretasi import interpretasi_cluster
from utils.strategi import (
    rekomendasi_strategi,
    penjelasan_strategi
)

st.title("📚 Strategi Pembelajaran")

# ==========================
# Cek apakah sudah segmentasi
# ==========================

if "hasil_segmentasi" not in st.session_state:

    st.warning("""
    ⚠️ Silakan lakukan proses segmentasi terlebih dahulu
    pada halaman **Segmentasi Siswa**.
    """)

    st.stop()

st.success("✅ Hasil segmentasi berhasil ditemukan.")

# ==========================
# Mengambil data dari session_state
# ==========================

hasil = st.session_state["hasil_segmentasi"]
hasil_filter = st.session_state.get(
    "hasil_filter",
    hasil
)

kelas_dipilih = st.session_state.get(
    "kelas_dipilih",
    "Semua Kelas"
)

if kelas_dipilih == "Semua Kelas":
    hasil_filter = hasil.copy()
else:
    hasil_filter = hasil[
        hasil["KELAS"] == kelas_dipilih
    ].copy()

# Cluster yang ada pada hasil filter
cluster_aktif = sorted(
    hasil_filter["CLUSTER"].unique()
)

centroid_df = st.session_state["centroid_df"]

interpretasi = interpretasi_cluster(centroid_df)

st.markdown("---")

st.subheader("📖 Rekomendasi Strategi Pembelajaran")

for cluster, info in interpretasi.items():
    nomor_cluster = int(cluster.split()[-1]) - 1

    if nomor_cluster not in cluster_aktif:
        continue

    strategi = rekomendasi_strategi(
        info["akademik"],
        info["ekstrakurikuler"]
    )

    with st.container(border=True):

        st.markdown(f"## {cluster}")

        st.markdown("### Karakteristik")

        st.write(info["deskripsi"])

        st.markdown("### Strategi Pembelajaran")

        strategi_list = strategi.split("\n")

        for item in strategi_list:
           
           with st.container(border=True):

                st.markdown (f"#### 📘 {item}")

                st.markdown("**Penerapan**")

                st.write(
                penjelasan_strategi(item)
            )

        st.markdown("")