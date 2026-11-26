from sklearn.ensemble import RandomForestClassifier

#Constants
N_ESTIMATORS = 10

def random_forest(X, Y):
    clf = RandomForestClassifier(N_ESTIMATORS)
    clf = clf.fit(X, Y)

    return clf