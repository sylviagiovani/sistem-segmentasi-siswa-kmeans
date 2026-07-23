def rekomendasi_strategi(akademik, ekstrakurikuler):
    """
    Mengembalikan rekomendasi strategi pembelajaran berdasarkan
    kemampuan akademik dan tingkat partisipasi ekstrakurikuler.
    """

    # Akademik Rendah
    if akademik == "rendah":

        if ekstrakurikuler == "rendah":
            return (
                "Remedial\n"
                "Tutor Sebaya\n"
                "Pendampingan Belajar\n"
                "Evaluasi Berkala"
            )

        elif ekstrakurikuler == "sedang":
            return (
                "Remedial\n"
                "Tutor Sebaya\n"
                "Latihan Terstruktur\n"
                "Pendampingan Belajar"
            )

        else:  # tinggi
            return (
                "Remedial\n"
                "Project Based Learning\n"
                "Pembelajaran Kontekstual"
            )

    # Akademik Sedang
    elif akademik == "sedang":

        if ekstrakurikuler == "rendah":
            return (
                "Cooperative Learning\n"
                "Problem Based Learning\n"
                "Peningkatan Motivasi"
            )

        elif ekstrakurikuler == "sedang":
            return (
                "Cooperative Learning\n"
                "Problem Based Learning"
            )

        else:  # tinggi
            return (
                "Project Based Learning\n"
                "Cooperative Learning\n"
                "Pengembangan Kepemimpinan"
            )

    # Akademik Tinggi
    else:

        if ekstrakurikuler == "rendah":
            return (
                "Pengayaan\n"
                "Problem Based Learning\n"
                "Mendorong Partisipasi Ekstrakurikuler"
            )

        elif ekstrakurikuler == "sedang":
            return (
                "Pengayaan\n"
                "Project Based Learning\n"
                "Problem Based Learning"
            )

        else:  # tinggi
            return (
                "Pengayaan\n"
                "Project Based Learning\n"
                "Pengembangan Kepemimpinan\n"
                "Tutor Sebaya"
            )
        
# =====================================================
# PENJELASAN SETIAP STRATEGI
# =====================================================       
PENJELASAN_STRATEGI = {

    "Remedial":
    "Guru memberikan pembelajaran ulang, latihan tambahan, atau bimbingan khusus kepada siswa yang belum mencapai kompetensi yang diharapkan sehingga pemahaman siswa terhadap materi dapat meningkat.",

    "Tutor Sebaya":
    "Guru menunjuk siswa yang memiliki pemahaman lebih baik untuk membantu teman sekelompoknya dalam memahami materi sehingga tercipta pembelajaran yang saling mendukung.",

    "Pendampingan Belajar":
    "Guru memberikan bimbingan secara lebih intensif kepada siswa melalui pembelajaran individu maupun kelompok kecil agar kesulitan belajar dapat diatasi.",

    "Evaluasi Berkala":
    "Guru melakukan penilaian secara berkala untuk memantau perkembangan hasil belajar siswa dan menentukan tindak lanjut pembelajaran.",

    "Latihan Terstruktur":
    "Guru memberikan latihan yang disusun secara bertahap mulai dari tingkat kesulitan rendah hingga tinggi untuk memperkuat pemahaman konsep siswa.",

    "Project Based Learning":
    "Guru memberikan proyek yang berkaitan dengan materi pembelajaran sehingga siswa dapat menghasilkan suatu produk atau karya melalui proses perencanaan, pelaksanaan, dan presentasi hasil proyek.",

    "Pembelajaran Kontekstual":
    "Guru mengaitkan materi pembelajaran dengan situasi nyata yang dekat dengan kehidupan siswa sehingga pembelajaran menjadi lebih bermakna dan mudah dipahami.",

    "Cooperative Learning":
    "Guru mengorganisasi siswa dalam kelompok kecil agar mereka dapat bekerja sama, berdiskusi, dan saling membantu dalam mencapai tujuan pembelajaran.",

    "Problem Based Learning":
    "Guru menyajikan suatu permasalahan nyata sebagai dasar pembelajaran sehingga siswa mampu berpikir kritis, menganalisis permasalahan, dan menemukan solusi secara mandiri maupun kelompok.",

    "Peningkatan Motivasi":
    "Guru memberikan penguatan positif, penghargaan, dan umpan balik yang membangun untuk meningkatkan semangat dan motivasi belajar siswa.",

    "Pengayaan":
    "Guru memberikan materi, tugas, atau aktivitas yang lebih menantang kepada siswa yang telah menguasai kompetensi dasar agar potensi akademiknya berkembang secara optimal.",

    "Pengembangan Kepemimpinan":
    "Guru memberikan kesempatan kepada siswa untuk menjadi ketua kelompok, koordinator proyek, atau memimpin kegiatan pembelajaran guna melatih kemampuan kepemimpinan dan tanggung jawab.",

    "Mendorong Partisipasi Ekstrakurikuler":
    "Guru mendorong siswa mengikuti kegiatan ekstrakurikuler yang sesuai dengan minat dan bakatnya untuk mengembangkan keterampilan sosial, kepemimpinan, dan potensi non-akademik."
}   
def penjelasan_strategi(nama_strategi):

    return PENJELASAN_STRATEGI.get(
        nama_strategi,
        "Belum tersedia penjelasan."
    )