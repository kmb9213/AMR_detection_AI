Project Title: Detecting Antibiotic Resistance Genes In Bacteria With Machine Learning

Abstract:
Currently, antimicrobial compounds, including antibiotics, are the best available form of treatment for a variety of infections. As antimicrobial use increases, the organisms they are meant to fight are exposed to these compounds more often. This exposure gives resistant organisms an advantage, leading to the spread of resistance alleles throughout microbial populations. Bacterial pathogens like Staphylococcus aureus and Neisseria gonorrhoeae are becoming much harder to treat as different strains become resistant to different types of antibiotics. In this project, K-nearest neighbors, random forest, and neural network classifiers were trained to predict antibiotic resistance genes in bacterial chromosomal and plasmid DNA sequences. Seven classes of antibiotic resistance genes used for training were a subset of the NCBI Pathogen Isolates Reference Gene database, and the non-resistance genes were a subset of NCBI Gene. Several models generated from each algorithm were evaluated for efficiency, accuracy, precision, and recall through ten-fold cross-validation. The best-performing K-nearest neighbors model was the most efficient choice but was the least accurate. Conversely, the best-performing neural network was the most accurate model but the least efficient. The best-performing random forest model balanced accuracy with efficiency. All three algorithms are suitable choices for classifying antibiotic resistance genes.

Developer: Kaylee Butler

Instructions:
Ensure the data folder is downloaded. Run the code/selected_models.py program on the terminal and follow the prompts it prints on the screen.
The data/hemoglobin.fasta file can be used as a test, since it was not used to train any of the models. Modify the code/Evaluation.py file
to see cross evaluation results for a desired algorithm.