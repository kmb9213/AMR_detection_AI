import Random_Forest
import KNN
import Neural_Network
import Fasta_helper
import time

#Constants
TRAINING = 0
LABELS = 1
NUM_CLASSES = 8

def leave_one_out_cross_validation(matrix, n, model):
    #Determine the values of X, Y, and m
    X = matrix[TRAINING]
    Y = matrix[LABELS]
    m = len(X)
    results = []

    #for calculating precision and recall
    tp = [0] * NUM_CLASSES
    fp = [0] * NUM_CLASSES
    fn = [0] * NUM_CLASSES

    #for determining efficiency
    times = []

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
        ai_start = time.perf_counter()
        clf = model(trainX, trainY, n)
        ai_stop = time.perf_counter()

        #Test the model
        predicted = clf.predict(testX)[0]

        #Determine true positives, false positives, and false negatives
        if(predicted == testY):
            results.append(1)
            tp[testY] += 1
        else:
            results.append(0)
            fn[testY] += 1
            fp[predicted] += 1

        #Determine efficiency
        times.append(ai_stop - ai_start)

    #Compute overall accuracy
    num_correct = 0
    for value in results:
        num_correct += value
    accuracy = num_correct / m

    #Compute the precision and recall of each class
    p = [0] * NUM_CLASSES
    r = [0] * NUM_CLASSES

    for i in range(NUM_CLASSES):
        p[i] = tp[i] / (tp[i] + fp[i])
        r[i] = tp[i] / (tp[i] + fn[i])


    #Compute average efficiency
    efficiency = 0
    for t in times:
        efficiency += t
    efficiency /= len(times)

    #Return the number of correct classifications, total classifications, and overall accuracy
    return (num_correct, accuracy, p, r, efficiency)


def cross_validation(matrix, n, model, fold):
    #Find X and Y
    X = matrix[0]
    Y = matrix[1]

    #Store counts of true positives, true negatives, false positives, and false negatives
    tp = [0] * NUM_CLASSES
    fn = [0] * NUM_CLASSES
    fp = [0] * NUM_CLASSES

    #Store training times
    times = []
    
    for i in range(fold):
        #Create training and testing matricies
        trainX = []
        trainY = []
        testX = []
        testY = []

        #Split dataset into training and testing subsets
        for j in range(len(X)):
            if((i % fold) == (j % fold)):
                testX.append(X[j])
                testY.append(Y[j])
                #print("testing sample", i)
            else:
                trainX.append(X[j])
                trainY.append(Y[j])
                #print("training sample", i)

        #Make and time prediction
        start = time.perf_counter()
        clf = model(trainX, trainY, n)
        stop = time.perf_counter()

        predicted = clf.predict(testX)

        #Update confusion matrix counts
        for j in range(len(testY)):
            if(testY[j] == predicted[j]):
                tp[testY[j]] += 1
            else:
                fp[predicted[j]] += 1
                fn[testY[j]] += 1

        #Add training time to efficiency
        times.append(stop - start)

    #Calculate accuracy
    num_correct = 0
    for count in tp:
        num_correct += count
    accuracy = num_correct / len(X)

    #Calculate precision and recall for each class
    p = []
    r = []
    for i in range(NUM_CLASSES):
        if(tp[i] + fp[i] == 0):
            p.append(0)
            r.append(0)
        else:
            p.append(tp[i] / (tp[i] + fp[i]))
            r.append(tp[i] / (tp[i] + fn[i]))

    #Calculate average time
    efficiency = 0
    for t in times:
        efficiency += t
    efficiency /= len(times)

    #return validation information
    return (num_correct, accuracy, p, r, efficiency)

def main():
    
    for k in range(3, 8):
        print("k =", k)

        for n in range(1, 15):
            paths = Fasta_helper.get_paths()

            mat_start = time.perf_counter()
            matrix = Fasta_helper.get_training_matrix(paths, k)
            mat_stop = time.perf_counter()

            result = cross_validation(matrix, n, KNN.knn, 10)

            print("  n =", n)

            print("    Time to build training matrix:", mat_stop - mat_start, "seconds")
            print("    Average time to train model:", result[4])

            print("    Number of correct classifications:", result[0])
            print("    Accuracy:", result[1])

            p = result[2]
            r = result[3]

            #Determine precision and recall for each class
            for i in range(NUM_CLASSES):
                print("    Class:", i)
                print("      precision =", p[i])
                print("      recall =", r[i])

            print()

main()