#1.Genetic Code Dictionary
genetic_code={
    "AUG":"Met",
    "AUA":"Ile",
    "AUC":"Ile",
    "AUU":"Ile",
    "ACG":"Thr",
    "ACA":"Thr",
    "ACC":"Thr",
    "ACU":"Thr",
    "AGG":"Arg",
    "AGA":"Arg",
    "AGC":"Ser",
    "AGU":"Ser",
    "AAG":"Lys",
    "AAA":"Lys",
    "AAC":"Asn",
    "AAU":"Asn",
    "GUG":"Val",
    "GUA":"Val",
    "GUC":"Val",
    "GUU":"Val",
    "GCG":"Ala",
    "GCA":"Ala",
    "GCC":"Ala",
    "GCU":"Ala",
    "GGG":"Gly",
    "GGA":"Gly",
    "GGC":"Gly",
    "GGU":"Gly",
    "GAG":"Glu",
    "GAA":"Glu",
    "GAC":"Asp",
    "GAU":"Asp",
    "CUG":"Leu",
    "CUA":"Leu",
    "CUC":"Leu",
    "CUU":"Leu",
    "CCG":"Pro",
    "CCA":"Pro",
    "CCC":"Pro",
    "CCU":"Pro",
    "CGG":"Arg",
    "CGA":"Arg",
    "CGC":"Arg",
    "CGU":"Arg",
    "CAG":"Gln",
    "CAA":"Gln",
    "CAC":"His",
    "CAU":"His",
    "UUG":"Leu",
    "UUA":"Leu",
    "UUC":"Phe",
    "UUU":"Phe",
    "UCG":"Ser",
    "UCA":"Ser",
    "UCC":"Ser",
    "UCU":"Ser",
    "UGG":"Trp",
    "UGA":"Stop",
    "UGC":"Cys",
    "UGU":"Cys",
    "UAG":"Stop",
    "UAA":"Stop",
    "UAC":"Tyr",
    "UAU":"Tyr",
}
#2.Molecular Mass Dictionary
amino_acid_mass={
    "Ala":89.09,
    "Arg":174.20,
    "Asp":133.10,
    "Asn":132.12,
    "Cys":121.16,
    "Glu":147.13,
    "Gln":128.13,
    "Gly":75.07,
    "His":155.16,
    "Ile":131.17,
    "Leu":131.17,
    "Lys":146.19,
    "Met":149.21,
    "Phe":165.19,
    "Pro":115.13,
    "Ser":105.09,
    "Thr":119.12,
    "Trp":204.23,
    "Tyr":181.19,
    "Val":117.15,
}
#3.DNA Sequence Input and Validation
dna_sequence = input("Please enter a DNA sequence: ")
#Convert input to uppercase
dna_sequence = dna_sequence.upper()
#Remove whitespace
dna = dna_sequence.split()
dna_sequence = "".join(dna)
#Check whether the input sequence is empty
sequence_set = set(dna_sequence)
if not sequence_set:
    print("DNA sequence cannot be empty")
else:
    #Check whether all nucleotides are valid DNA bases
    valid_bases = {"A", "T", "C", "G"}
    if sequence_set.issubset(valid_bases):
        print ("DNA sequence: ",dna_sequence)
        #4.DNA Sequence Analysis
        #Calculate the length of the DNA sequence
        sequence_length = len(dna_sequence)
        print("Sequence length: ",sequence_length)
        #Count the number of each nucleotide
        a_count = dna_sequence.count("A")
        t_count = dna_sequence.count("T")
        c_count = dna_sequence.count("C")
        g_count = dna_sequence.count("G")
        print("Amount of A: ",a_count)
        print("Amount of T: ",t_count)
        print("Amount of C: ",c_count)
        print("Amount of G: ",g_count)
        #Calculate GC content as a percentage
        gc_content = round(((c_count + g_count) / sequence_length) * 100,2)
        print("GC content: ",gc_content,"%")
        #5.Complementary and Reverse Complementary Sequences
        #Generate the complementary DNA strand using base pairing rule
        complement = dna_sequence.replace("A","B")
        complement = complement.replace("T","A")
        complement = complement.replace("B","T")
        complement = complement.replace("G","D")
        complement = complement.replace("C","G")
        complement = complement.replace("D","C")
        print("Complementary sequence: ",complement)
        #Reverse the complementary strand to obtain the reverse complement
        reverse_complement = complement[::-1]
        print("Reverse complement: ",reverse_complement)
        #6.DNA Transcription
        #Transcribe the DNA coding strand into RNA by replacing thymine (T) with Uracil (U)
        rna_sequence = dna_sequence.replace("T","U")
        print("RNA sequence:",rna_sequence)
        #7.DNA Translation and ORF Identification
        #Initialize the amino acid list and locate the first start codon (AUG)
        amino_acids = []
        start_index = rna_sequence.find("AUG")
        if start_index == -1:
            print("Warning: No start codon found")
        else:
            print("Codons: ")
            stop_found = False
            invalid_codon = False
            #Read the RNA sequence in groups of three nucleotides (codons)
            for i in range(start_index,len(rna_sequence),3):
                codon = rna_sequence[i:i+3]
                if len(codon) == 3:
                    print(codon)
                    #Translate each codon using the genetic code dictionary
                    if codon not in genetic_code:
                        print("Warning: Invalid codon: ",codon)
                        invalid_codon = True
                        break
                    elif genetic_code.get(codon) == "Stop":
                        stop_found = True
                        break
                    else:
                        amino_acids.append(genetic_code.get(codon))
                #Identify incomplete codons at the end of the sequence
                else:
                    print("Incomplete codon: ",codon)
            #Identify whether stop codon appears
            if start_index != -1 and not stop_found and not invalid_codon:
                print("Warning: No stop codon found")
            #Join translated amino acids to form the protein sequence
            protein_sequence = "-".join(amino_acids)
            print("Protein sequence: ",protein_sequence)
        print("Number of amino acids: ",len(amino_acids))
        #8.Protein Molecular Mass Calculation
        protein_mass = 0
        if len(amino_acids) > 0:
            for i in amino_acids:
                protein_mass += amino_acid_mass.get(i)
            #Substract the mass of water lost during peptide bond formation
            protein_mass = protein_mass - 18.015 * (len(amino_acids) - 1)
            print(f"Protein mass: {protein_mass:.2f}Da")
        else:
            print("No amino acids to calculate protein mass")
    else:
        print("Invalid DNA sequence")
    
