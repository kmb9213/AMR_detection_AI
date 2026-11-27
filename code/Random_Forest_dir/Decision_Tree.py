import math

def gini_impurity(n, node):
    """
    This function calculates the gini impurity for a given node.

    Arguments:
    n (int): The number of classes
    node (node): A subset of the training data

    Returns"
    (float): The gini impurity value of the node
    """
    class_count = [0] * n #Stores the number of instances of each class in the node

    #Determine and count the class of each sample 
    for sample in node:
        cl = sample[len(sample) - 1]
        class_count[cl] += 1

    gini = 1 #The gini impurity value

    #Subtract the preportion of each class in the node squared from the gini impurity
    for pi in class_count:
        gini -= math.pow(pi/len(node), 2)

    return gini 
