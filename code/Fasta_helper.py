import numpy
import math
import pathlib

#Global Variables for deoxyribonucleotide base numerical values
G = 0
C = 1
A = 2
T = 3

def fasta_to_kmer(file_string, k):
    """
    This function converts the DNA sequence in a FASTA file into an list with
    the number of instances of each possible k-mer found in the sequence. The
    k-mers in the list are stored in the order: GG...GG, GG...GC, GG..GA,
    GG..GT, GG...CG, ..., TT...TT.
    
    Arguments:
    file_string (str): the relative path to the FASTA file
    k (int): the length of the k-mers

    Returns:
    (list) A count of the number of intances of each k-mer in the sequence
    """
    seq = [] #The integer value of the DNA sequence
    k_mer_count = [0] * int(math.pow(4, k))

    #Open the FASTA file
    with open(file_string) as file:
        
        title = next(file) #Skip the first line  

        #Itterate through each line in the file to turn the sequence into a list 
        # of numerical values
        for line in file:

            #Iterate through each base and convert it to a numerical value
            for char in line:
                c = 5
                if(char == "G"):
                    c = G
                elif(char == "C"):
                    c = C
                elif(char == "A"):
                    c = A
                elif(char == "T"):
                    c = T

                #Skip if the character is not a DNA base
                else:
                    continue
                
                seq.append(c) #Add the numerical value to sequence

        #Count the number of times each k-mer appears in the sequence
        while(len(seq) >= k):
            index = 0 #The index of the current k-mer in k_mer_count
            n = k - 1 #The index of a nucleotide in seq

            #Determine the index the count for the current k-mer is stored in
            for i in range(0, k):
                index += seq[n] * int(math.pow(4, i))
                n -= 1

            k_mer_count[index] += 1 #Increase the count by 1 for the current k-mer
            seq.pop(0) #Remove the first base from the seq to move to the next k-mer

    return k_mer_count 
            

def get_paths():
    """
    This function creates a list that stores a list containing each path to a directory
    of Fasta files for a gene in an index corresponding to the class of the genes. The
    eight classes of genes currently included are Non-Resistance (0), B-lactamases (1),
    Carbapenemases (2), ESBLs (3), Methicilin Resistance (4), Glycopeptide Resistance
    (5), Macrolide Resistance (6), and Fluoroquinolones (7).

    Returns:
    (list) A list of lists of paths to directories
    """
    paths = []

    #Class 0: Non-resistance
    paths.append([pathlib.Path("data/non_AMR")])
    
    #Class 1: B-lactamases (CMY-2 and FOX)
    cmy_2 = pathlib.Path("data/CMY-2")
    fox = pathlib.Path("data/FOX")
    paths.append([cmy_2, fox])

    #Class 2: Carbapenemases (blaKPC, IMP, VIM, NDM, and OXA)
    bla_kpc = pathlib.Path("data/blaKPC")
    imp = pathlib.Path("data/IMP")
    vim = pathlib.Path("data/VIM")
    ndm = pathlib.Path("data/NDM")
    oxa = pathlib.Path("data/OXA")
    paths.append([bla_kpc, imp, vim, ndm, oxa])

    #Class 3: ESBLs (CTX-M)
    ctx_m = pathlib.Path("data/blaCTX-M")
    paths.append([ctx_m])

    #Class 4: Methicillin resistance (mecA)
    mec_a = pathlib.Path("data/mecA")
    paths.append([mec_a])

    #Class 5: Glycopeptide resistance (vanA)
    van_a = pathlib.Path("data/vanA")
    paths.append([van_a])

    #Class 6: Macrolide resistance (ermB)
    erm_b = pathlib.Path("data/ermB")
    paths.append([erm_b])

    #Class 7: Fluoroquinolone (qnr)
    qnr = pathlib.Path("data/qnr")
    paths.append([qnr])

    return paths


def get_training_matrix(paths, k):
    """
    This function builds a matrix out of the FASTA files in found in the directories listed
    in paths. The data in the matrix is labeled for use in supervised machine learning.

    Arguments:
    paths (list): A list of lists of paths to directories
    k (int): the length of the k-mers to split the DNA sequences into

    Returns:
    (numpy.array): An array containing the k-mer counts and classes for each
        DNA sequence in the training set.

    """
    i = 0 #The class of the data
    X = [] #The training data
    Y = [] #The training labels

    #Iterate through each list of directory paths in paths
    for list in paths:

        #Iterate through each path in the list of paths
        for path in list:

            #Iterate through each file in the directory
            for file_string in path.iterdir():
                current = fasta_to_kmer(file_string, k) #Conver the current sequence into k-mers
                Y.append(i) #Add the class number for the sequence to the training labels
                X.append(current) #Add the k-mer count and class number to the training data
        
        i += 1 #Change class when moving to the next list in paths

    return (numpy.array(X), numpy.array(Y))



def main():
    """
    TEST FUNCTION. DELETE THIS LATER!
    """
    paths = get_paths()
    matrix = get_training_matrix(paths, 3)
    X = matrix[0]
    Y = matrix[1]
    i = 200
    print("Complete:\n", X[i])
    print("Class:", Y[i])
    print(len(X))

#main()