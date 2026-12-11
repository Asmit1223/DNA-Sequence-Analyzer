
# Project: DNA Sequence Analyzer
# Language: Python

print("===== DNA SEQUENCE ANALYZER =====")

# Take DNA sequence from user
dna = input("Enter your DNA sequence: ").upper()

# Check valid DNA bases
valid_bases = {"A", "T", "G", "C"}

if not dna or not set(dna).issubset(valid_bases):
    print("Invalid DNA sequence!")

else:
    # Calculate sequence length
    length = len(dna)

    # Count DNA bases
    A = dna.count("A")
    T = dna.count("T")
    G = dna.count("G")
    C = dna.count("C")

    # Calculate GC and AT percentage
    gc = ((G + C) / length) * 100
    at = ((A + T) / length) * 100

    # Calculate reverse complement
    complement = dna.translate(
        str.maketrans("ATGC", "TACG")
    )

    reverse_complement = complement[::-1]

    # Display results
    print("\n===== DNA ANALYSIS REPORT =====")

    print("DNA Length:", length)
    print("Adenine (A):", A)
    print("Thymine (T):", T)
    print("Guanine (G):", G)
    print("Cytosine (C):", C)

    print("GC Content:", round(gc, 2), "%")
    print("AT Content:", round(at, 2), "%")

    print("Reverse Complement:", reverse_complement)

    print("\nAnalysis Completed Successfully!")

