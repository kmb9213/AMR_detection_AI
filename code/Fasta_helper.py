import numpy
import math

#Global Variables for deoxyribonucleotide base numerical values
G = 0
C = 1
A = 2
T = 3

def fasta_to_kmer(file_string, k, X):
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
    k_mer_count = [0] * int(math.pow(4, k)) #A list that stores the number
        #of times each possible k-mer appears in seq.
    

    #Open the FASTA file
    with open(file_string) as file:
        count = 0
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
                elif(char == ">"):
                    kmer_counter(seq, k_mer_count, k)
                    count += 1
                    X.append(k_mer_count)
                    k_mer_count = [0] * int(math.pow(4, k))
                    break

                #Skip if the character is not a DNA base
                else:
                    break
                
                if(c != 5):
                    seq.append(c) #Add the numerical value to sequence
    
    #Add the last sequence
    kmer_counter(seq, k_mer_count, k)
    count += 1
    X.append(k_mer_count)
    return count

def kmer_counter(seq, k_mer_count, k):
    """
    This function counts the number of times each possible k-mer of length k can
    be found in a given DNA sequence. The counts of each k-mer are stored in the
    order GG...G, GG...C, GG...A, GG...T, ..., TT...T.

    Arguments:
    seq (int): A DNA sequence, where each base has been replaced by a number
    k_mer_count (list): A list of the number of times each k-mer appears in seq.
    k (int): The length of the k-mers.
    """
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
    non_amr = "data/non_amr.fasta"
    paths.append([non_amr])
    
    #Class 1: B-lactamases (CMY-2 and FOX)
    cmy_2 = "data/CMY.fasta"
    fox = "data/FOX.fasta"
    paths.append([cmy_2, fox])

    #Class 2: Carbapenemases (blaKPC, IMP, VIM, NDM, and OXA)
    bla_kpc = "data/KPC.fasta"
    imp = "data/IMP.fasta"
    vim = "data/VIM.fasta"
    ndm = "data/NDM.fasta"
    oxa = "data/OXA.fasta"
    paths.append([bla_kpc, imp, vim, ndm, oxa])

    #Class 3: ESBLs (CTX-M)
    ctx_m = "data/CTX.fasta"
    paths.append([ctx_m])

    #Class 4: Methicillin resistance (mecA)
    mec_a = "data/mecA.fasta"
    paths.append([mec_a])

    #Class 5: Glycopeptide resistance (vanA)
    van_a = "data/van.fasta"
    paths.append([van_a])

    #Class 6: Macrolide resistance (ermB)
    erm_b = "data/erm.fasta"
    paths.append([erm_b])

    #Class 7: Fluoroquinolone (qnr)
    qnr = "data/qnr.fasta"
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
        for file_string in list:
            count = fasta_to_kmer(file_string, k, X) #Conver the current sequence into k-mers
            for j in range(count):
                Y.append(i) #Add the class number for the sequence to the training labels
        
        i += 1 #Change class when moving to the next list in paths

    return (numpy.array(X), numpy.array(Y))

def preprocess(filename, k):
    """
    This function can be used to preprocess a fasta file to use in
    any of the AMR classification models.

    Arguments:
    filename (str): the relative path to the fasta file
    k (int): the k-mer length

    Returns:
    (numpy.array): the preprocessed gene to input into the model
    """
    
    #Open the FASTA file
    try:
        #Process and return the data 
        k_mer_count = []
        fasta_to_kmer(filename, k, k_mer_count)
        return numpy.array(k_mer_count)
    
    #Print an error message if the file cannot be opened
    except(FileNotFoundError):
        print("Sorry, file not found.")
        return None