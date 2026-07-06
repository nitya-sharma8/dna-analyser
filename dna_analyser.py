def validate_sequence(sequence):
    sequence = sequence.upper()
    for base in sequence:
        if base not in "ATGC":
            return False
    return True

def count_bases(sequence):
    sequence = sequence.upper()
    return {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C")
    }

def gc_content(sequence):
    sequence = sequence.upper()
    g_count = sequence.count("G")
    c_count = sequence.count("C")
    return round((g_count + c_count) / len(sequence) * 100, 2)

def complementary_strand(sequence):
    sequence = sequence.upper()
    complement = {"A": "T", "T": "A", "G": "C", "C": "G"}
    result = ""
    for base in sequence:
        result += complement[base]
    return result

def main():
    sequence = input("Enter DNA sequence: ")
    if not validate_sequence(sequence):
        print("Invalid sequence! Only A, T, G, C allowed.")
        return
    bases = count_bases(sequence)
    gc = gc_content(sequence)
    comp = complementary_strand(sequence)
    print(f"\nBase Counts: {bases}")
    print(f"GC Content: {gc}%")
    print(f"Complementary strand: {comp}")
main()