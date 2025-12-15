from utils import *
dna = input("Enter DNA sequence: ").upper()
if not is_valid_dna(dna):
    print("Invalid DNA sequence")
    exit()
print("GC Content:", gc_content(dna))
print("Reverse Complement:", reverse_complement(dna))
rna = transcribe_dna(dna)
print("RNA:", rna)
print("Protein:", translate_rna(rna))
