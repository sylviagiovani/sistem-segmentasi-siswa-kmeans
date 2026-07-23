from sklearn.cluster import KMeans

def hitung_elbow(data):

    inertia = []

    for k in range(1, 11):

        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        model.fit(data)

        inertia.append(model.inertia_)

    return inertia

from sklearn.cluster import KMeans

def proses_kmeans(data, jumlah_cluster):

    model = KMeans(
        n_clusters=jumlah_cluster,
        random_state=42,
        n_init=10
    )

    cluster = model.fit_predict(data)

    return cluster, model.cluster_centers_