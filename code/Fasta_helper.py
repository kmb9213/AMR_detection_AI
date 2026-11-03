#Nucleotide numerical values
G = 1
C = 2
A = 3
T = 4

def nucleotide_to_numerical(file_string):
    """
    This function converts a the DNA sequence in a fasta file into a integer value. 
    Add better documentation to this later
    """
    seq = 0 #The integer value of the DNA sequence

    with open(file_string) as file:
        title = next(file)
        for line in file:
            for char in line:
                c = 0

                if(char == 'G'):
                    c = G
                elif(char == 'C'):
                    c = C
                elif(char == 'A'):
                    c = A
                elif(char == 'T'):
                    c = T
                else:
                    continue

                seq *= 10
                seq += c

        return seq


#def label_training_data():
    #Class 0: Non-resistance
    
    #Class 1: B-lactamases (CMY-2 and FOX)

    #Class 2: Carbapenemases (blaKPC, IMP, VIM, NDM, and OXA)

    #Class 3: ESBLs (CTX-M)

    #Class 4: Methicillin resistance (mecA)

    #Class 5: Glycopeptide resistance (vanA)

    #Class 6: Macrolide resistance (ermB)

    #Class 7: Fluoroquinolone (qnr)


def main():
    file = "data/MecA/S_aureus_171_MecA.fasta"
    sol = nucleotide_to_numerical(file)
    print("Staphylococcus aureus strain 171 MecA gene:\n", sol, sep="")
    print()
    file = "data/MecA/S_aureus_346_MecA.fasta"
    sol = nucleotide_to_numerical(file)
    print("Staphylococcus aureus strain 346 MecA gene:\n", sol, sep="")
    print()

main()