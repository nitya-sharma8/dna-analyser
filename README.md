# 🧬 DNA Sequence Analyser

> A Python tool for analyzing DNA sequences with applications in Indian genomic healthcare — including sickle cell disease and beta-thalassemia screening.


![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## 🔍 What It Does

This tool takes a raw DNA sequence as input and computes:

- **Nucleotide frequency** — Count of A, T, G, C
- **GC Content (%)** — Indicator of sequence stability
- **Complementary strand** — Watson-Crick base pairing
- **Transcription output** — DNA → mRNA conversion

---

## 🇮🇳 Why It Matters for Indian Healthcare

India carries one of the world's highest burdens of hemoglobin disorders:
- ~10,000 children born with sickle cell disease annually
- ~40 million carriers of beta-thalassemia trait

Sequence analysis tools like this form the first step in mutation screening pipelines. This project is a foundational prototype for accessible genomic tools tailored to Indian population data.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x

### Installation
```bash
git clone https://github.com/nitya-sharma8/dna-analyser.git
cd dna-analyser
python dna_analyser.py
```
---
## 💻 Sample Output
```
Enter DNA sequence: ATGCGTAACGT

Base Counts: {'A': 3, 'T': 3, 'G': 3, 'C': 2}
GC Content: 45.45%
Complementary strand: TACGCATTGCA
```

---

## 🗺️ Roadmap

- [x] Nucleotide frequency counter
- [x] GC content calculator
- [x] Complementary strand generator
- [ ] FASTA file input support
- [ ] Codon to amino acid translation

---

## 🧑‍💻 Built By

**Nitya Sharma** — BSc Biotechnology, Manipal University Jaipur

[GitHub](https://github.com/nitya-sharma8)

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.








