from Bio import Entrez, SeqIO

Entrez.email = "vaishnavisingoju2312@gmail.com"

species = {
    "Human": "NC_012920.1",
    "Chimpanzee": "NC_001643.1",
    "Gorilla": "NC_001645.1",
    "Orangutan": "NC_001646.1",
    "Gibbon": "NC_002082.1",
    "Mouse": "NC_005089.1",
}

records = []
for name, acc in species.items():
    handle = Entrez.efetch(db="nucleotide", id=acc, rettype="fasta", retmode="text")
    rec = SeqIO.read(handle, "fasta")
    handle.close()
    print(name, acc, "->", rec.description, "|", len(rec.seq), "bp")
    rec.id = name
    rec.description = acc
    records.append(rec)

SeqIO.write(records, "data/sequences.fasta", "fasta")
print("Saved", len(records), "sequences to data/sequences.fasta")
