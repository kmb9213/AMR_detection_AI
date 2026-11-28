from sklearn.neighbors import KNeighborsClassifier

def knn(X, Y, n_neighbors):
    k_neighbors = KNeighborsClassifier(n_neighbors)
    k_neighbors.fit(X, Y)

    return k_neighbors