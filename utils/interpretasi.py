def interpretasi_cluster(centroid_df):

    hasil = {}

    for cluster in centroid_df.index:

        data = centroid_df.loc[cluster]

        # Rata-rata akademik
        rata_akademik = (
            data["MATEMATIKA"] +
            data["B.INDONESIA"] +
            data["IPA"]
        ) / 3

        ekstra = data["EKSTRAKULIKULER"]

        # ======================
        # Kategori Akademik
        # ======================

        if rata_akademik >= 0.5:
            akademik = "tinggi"
        elif rata_akademik <= -0.5:
            akademik = "rendah"
        else:
            akademik = "sedang"

        # ======================
        # Kategori Ekstrakurikuler
        # ======================

        if ekstra >= 0.5:
            ekstrakurikuler = "tinggi"
        elif ekstra <= -0.5:
            ekstrakurikuler = "rendah"
        else:
            ekstrakurikuler = "sedang"

        # ======================
        # Interpretasi
        # ======================

        deskripsi = (
            f"Siswa pada {cluster} memiliki "
            f"kemampuan akademik {akademik} "
            f"serta tingkat partisipasi ekstrakurikuler "
            f"{ekstrakurikuler}."
        )

        hasil[cluster] = {
            "akademik": akademik,
            "ekstrakurikuler": ekstrakurikuler,
            "deskripsi": deskripsi
        }

    return hasil