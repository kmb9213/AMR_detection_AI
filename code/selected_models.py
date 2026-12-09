import KNN
import Neural_Network
import Random_Forest
import Fasta_helper

def get_KNN_model():
    """
    This function creates a trained K-nearest neighbor model to detect AMR genes that checks the two
    nearest neighbors of each gene it classifies and reads DNA sequences using a k-mer size of 3.

    Returns
    (sklearn.KNeighborsClassifier): A trained KNN classifier
    """
    #The knn model with the best performance was k = 3, n = 2
    k = 3 #k-mer size
    n = 2 #number of neighbors to check

    #Preprocess Training Data
    paths = Fasta_helper.get_paths()
    matrix = Fasta_helper.get_training_matrix(paths, k)

    #Return a trained model
    return KNN.knn(matrix[0], matrix[1], n)


def get_random_forest_model():
    """
    This function creates a trained random forest model to detect AMR genes that 300 decision trees
    for each gene it classifies and reads DNA sequences using a k-mer size of 3.

    Returns
    (sklearn.RandomForestClassifier): A trained random forest classifier
    """
    #The random forest model with the best performance was k = 3, n = 300
    k = 3 #k-mer size
    n = 300 #number of decision trees

    #Preprocess Training Data
    paths = Fasta_helper.get_paths()
    matrix = Fasta_helper.get_training_matrix(paths, k)

    #Return a trained model
    return Random_Forest.random_forest(matrix[0], matrix[1], n)


def get_neural_network_model():
    """
    This function creates a trained neural network model to detect AMR genes that uses one hidden
    layer of 32 neurons to classify DNA sequences using a k-mer size of 6.

    Returns
    (sklearn.MLPclassifier): A trained neural network classifier
    """
    #The neural network model with the best performance was k = 6, n = (32, )
    k = 6 #k-mer size
    n = (32,) #number of neighbors to check

    #Preprocess Training Data
    paths = Fasta_helper.get_paths()
    matrix = Fasta_helper.get_training_matrix(paths, k)

    #Return a trained model
    return Neural_Network.neural_network(matrix[0], matrix[1], n)

def classify(filename, model, k):
    """
    This function classifies the gene or genes found in a given fasta file.

    Arguments:
    filename (str): the relative path to a fasta file
    model (function): the model to use to classify the gene
    k (integer): the k-mer size

    Returns:
    (list): the classifications
    """
    #Preprocess the data
    data = Fasta_helper.preprocess(filename, k)

    #Ensure preprocessing was successful
    if(data is not None):

        #Create and train a model
        classifier = model()

        #Classify the data
        return classifier.predict(data)

    else:
        return None

def print_result(result):
    """
    This function prints the results of classification in a readable list
    """
    for i in range(0, len(result)):
        print("gene ", i + 1, ": ", sep="", end = "")

        c = result[i]
        if(c == 0):
            print("not a resistance gene")
        elif(c == 1):
            print("encodes a beta-lactamase")
        elif(c == 2):
            print("encodes a carbapenemase")
        elif(c == 3):
            print("encodes an extended spectrum beta-lactamase")
        elif(c == 4):
            print("mecA gene")
        elif(c == 5):
            print("glycopeptide resistance gene")
        elif(c == 6):
            print("macrolide resistance gene")
        else:
            print("fluoroquinolone resistance gene")

def main():
    """
    The main function for this program.
    """
    stop = False
    choice = 5
    
    while(not stop):
        #Prompt user to select a classification model until a valid classifier is selected
        while(True):
            print("Please select a classification model:\n\t(1) KNN Classifier")
            print("\t(2) Random Forest Classifier\n\t(3) Neural Network")
            print("\t(4) Compare All \n\t(0) Quit")

            #Attempt to convert user input into an integer, if not possible, repeat prompt
            try:
                choice = int(input())
            except(ValueError):
                choice = 5

            #Break if a valid model choice was selected
            if(choice == 1 or choice == 2  or choice == 3 or choice == 4):
                break

            #End the program if 0 was selected
            elif(choice == 0):
                stop = True
                break
        
        #End the program if 0 was selected
        if(stop):
            break

        #Prompt the user to enter a file
        seq = input("Please enter the relative path to a fasta file: ")

        #Attempt knn classification
        if(choice == 1 or choice == 4):
            knn_class = classify(seq, get_KNN_model, 3)

            if(knn_class is not None):
                print("KNN results:")
                print_result(knn_class)
                print()
        
        #Attempt random forest classification
        if(choice == 2 or choice == 4):
            rf_class = classify(seq, get_random_forest_model, 3)

            if(rf_class is not None):
                print("Random forest results:")
                print_result(rf_class)
                print()
        
        #Attempt neural network classification
        if(choice == 3 or choice == 4):
            nn_class = classify(seq, get_neural_network_model, 6)

            if(nn_class is not None):
                print("Neural network results:\n")
                print_result(nn_class)
                print()

main()