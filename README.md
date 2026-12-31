DNA Sequence Analyzer

Project Overview

DNA Sequence Analyzer is a Python-based project designed to analyze DNA sequences and perform basic molecular biology operations. The program accepts a DNA coding sequence as input and performs nucleotide analysis, generates complementary sequences, transcribes DNA into RNA, and translates RNA into an amino acid sequence.

Features

	•	DNA Sequence Validation
	  ⁃	Checks whether the input sequence is empty
	  ⁃	Ensures the sequence contains only valid DNA bases (A, T, C, G)
	  ⁃	Handles lowercase input and whitespace
	•	Nucleotide Analysis
	  ⁃	Calculates DNA sequence length
	  ⁃	Counts the number of each nucleotide
	  ⁃	Calculates GC content as a percentage
	•	Complementary Sequence Analysis
	  ⁃	Generates the complementary DNA strand
	  ⁃	Generates the reverse complementary strand
	•	DNA Transcription
	  ⁃	Transcribes the DNA coding strand into an RNA sequence by replacing T with U
	•	RNA Translation
	  ⁃	Identifies the first start codon (AUG)
	  ⁃	Turns the RNA sequence into codons
	  ⁃	Translates codons into amino acids using the genetic code
	  ⁃	Detects stop codons and incomplete codons
	  ⁃	Warns invalid codons and missing start or stop codons
	•	Protein Analysis
	  ⁃	Calculates the number of amino acids
	  ⁃	Estimate protein molecular mass based on amino acid residue masses and peptide bond formation

Requirements and How to Run

Requirements

	•	Python 3
	•	No external libraries are required
	
How to Run

	•	Download or clone this repository
	•	Opens the project folder
	•	Run the Python file: “DNA sequence analysis.py”
	•	Enter a DNA coding sequence when prompted
	•	The program will then analyze the DNA sequence and display the results

Example Input and Output

Example Input

	Enter a DNA sequence: ATGGCTGAATAA
	
Example Output

	DNA sequence:  ATGGCTGAATAA
	Sequence length:  12
	Amount of A:  5
	Amount of T:  3
	Amount of C:  1
	Amount of G:  3
	GC content:  33.33 %
	Complementary sequence:  TACCGACTTATT
	Reverse complement:  TTATTCAGCCAT
	RNA sequence: AUGGCUGAAUAA
	Codons: 
	AUG
	GCU
	GAA
	UAA
	Protein sequence:  Met-Ala-Glu
	Number of amino acids:  3
	Protein mass: 349.40Da

Limitations

	•	The program assumes the input is a DNA coding strand in the 5’ to 3’ direction
	•	Only standard DNA bases (A, T, C, G) are accepted
	•	Translation begins at the first start codon (AUG)
	•	The program does not identify multiple open reading frames (ORFs)
	•	Protein molecular mass is an estimate based on the average residue masses of amino acids
