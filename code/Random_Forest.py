from sklearn.ensemble import RandomForestClassifier


def random_forest(X, Y, n_estimators):
    clf = RandomForestClassifier(n_estimators)
    clf = clf.fit(X, Y)

    return clf