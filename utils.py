from collections import Counter
from codon_table import CODON_TABLE

def is_valid_dna(seq):
    return all(base in "ATGC" for base in seq)

def gc_content(seq):
    g = seq.count("G")
    c = seq.count("C")
    return round((g + c) / len(seq) * 100, 2)

def reverse_complement(seq):
    complement = {"A":"T", "T":"A", "G":"C", "C":"G"}
    return "".join(complement[base] for base in reversed(seq))

def transcribe_dna(seq):
    return seq.replace("T", "U")

def translate_rna(rna):
    protein = ""
    for i in range(0, len(rna)-2, 3):
        codon = rna[i:i+3]
        amino_acid = CODON_TABLE.get(codon, "")
        if amino_acid == "STOP":
            break
        protein += amino_acid
    return protein
