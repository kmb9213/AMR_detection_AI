from sklearn.neural_network import MLPClassifier

def neural_network(X, Y, hidden_layers):
    """
    This function trains and returns a neural network classifier

    Arguments:
    X (numpy.array): The training data
    Y (numpy.array): The labels for the training data
    hidden_layers (tuple): A tuple with a length equivalent to the
        desired number of hidden layers. The integer in each index
        represents the number of neurons in the corresponding
        hidden layer.

    Returns:
    (sklearn.MLPClassifier) A fully-trained MLP classifier
    """
    #Create and train an MLP classifier model
    nn = MLPClassifier(hidden_layers, max_iter=500)
    nn.fit(X, Y)

    return nn