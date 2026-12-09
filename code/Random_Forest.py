from sklearn.ensemble import RandomForestClassifier

def random_forest(X, Y, n_estimators):
    """
    This function trains and returns a random forest classifier

    Arguments:
    X (numpy.array): The training data
    Y (numpy.array): The labels for the training data
    n_estimators (int): The number of decision trees in the random forest

    Returns:
    (sklearn.RandomForestClassifier) A fully-trained random forest classifier
    """
    #Create and Train
    clf = RandomForestClassifier(n_estimators)
    clf = clf.fit(X, Y)

    return clf