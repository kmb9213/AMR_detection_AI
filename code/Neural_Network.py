from sklearn.neural_network import MLPClassifier

def neural_network(X, Y, hidden_layers):
    nn = MLPClassifier(hidden_layers, max_iter=500)
    nn.fit(X, Y)
    return nn