from sklearn.neighbors import KNeighborsClassifier

def knn(X, Y, n_neighbors):
    """
    This function trains and returns a K-nearest Neighbors classifier

    Arguments:
    X (numpy.array): The training data
    Y (numpy.array): The labels for the training data
    n_neighbors (int): The number of neighbors to check while classifying

    Returns
    (sklearn.KNeighborsClassifier) A fully-trained knn classifier
    """
    
    #Create and train a KNN model
    k_neighbors = KNeighborsClassifier(n_neighbors)
    k_neighbors.fit(X, Y)

    return k_neighbors