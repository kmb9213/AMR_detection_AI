import numpy
import Random_Forest
import Fasta_helper

#Constants
TRAINING = 0
LABELS = 1
N_ESTIMATORS = 10

def rf_leave_one_out_cross_validation(matrix, n_estimators):
    #Determine the values of X, Y, and m
    X = matrix[TRAINING]
    Y = matrix[LABELS]
    m = len(X)
    results = []


    for i in range(m):
        #set the data in index i as the test
        testX = X[i].reshape(1, -1)
        testY = Y[i]

        #Place the rest of the of the data in the training matrix
        trainX = []
        trainY = []
        for j in range(i):
            trainX.append(X[j])
            trainY.append(Y[j])
        for j in range(i+1, m):
            trainX.append(X[j])
            trainY.append(Y[j])

        #Train the model
        clf = Random_Forest.random_forest(trainX, trainY, n_estimators)

        #Test the model
        predicted = clf.predict(testX)

        #Determine accuracy
        if(predicted == testY):
            results.append(1)
        else:
            results.append(0)

    #Compute overall accuracy
    num_correct = 0
    for value in results:
        num_correct += value
    accuracy = num_correct / m

    #Return the number of correct classifications, total classifications, and overall accuracy
    return (num_correct, m, accuracy)


def main():
    #k = 4, n = 14
    #k = 3, n = 15
    for n in range(13, 21):
        for k in range(3, 5):
            paths = Fasta_helper.get_paths()
            matrix = Fasta_helper.get_training_matrix(paths, 3)
            result = rf_leave_one_out_cross_validation(matrix, n)
            print("k =", k)
            print("n_estimators =", n)
            print("Number of correct classifications:", result[0])
            print("Total number of classifications:", result[1])
            print("Accuracy:", result[2])
            print()

main()