import numpy
import math
import pathlib

G = 0
C = 1
A = 2
T = 3

def fasta_to_kmer(file_string, k):
    """
    This function converts a the DNA sequence in a fasta file into a integer value. 
    Add better documentation to this later
    """
    seq = [] #The integer value of the DNA sequence
    k_mer_count = [0] * int(math.pow(4, k))

    #Add each nucleotide to sequence
    with open(file_string) as file:
        
        title = next(file) 
        for line in file:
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
                else:
                    continue
                
                seq.append(c)

        while(len(seq) >= k):
            index = 0
            n = 0

            for i in range(0, k):
                index += seq[n] * int(math.pow(4, i))
                n += 1

            k_mer_count[index] += 1
            seq.pop(0)

    return k_mer_count
            

def get_paths():
    paths = []

    #Class 0: Non-resistance
    paths.append([])
    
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
    i = 0
    train = []

    for list in paths:
        for path in list:
            for file_string in path.iterdir():
                current = fasta_to_kmer(file_string, k)
                current.append(i)
                train.append(current)
        i += 1

    return numpy.array(train)



def main():
    paths = get_paths()
    matrix = get_training_matrix(paths, 5)
    print("Complete:\n", len(matrix), len(matrix[0]))

main()