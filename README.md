# Phylogenetic Tree of Primates (Mitochondrial DNA)

A small, beginner-friendly project that builds an **evolutionary tree** showing how closely related different primates are, using their mitochondrial DNA.

## What is this project about?

A phylogenetic tree shows evolutionary relationships between species. Species with more similar DNA sit closer together on the tree. Here I compared the complete mitochondrial genomes of 5 primates, with a mouse as an **outgroup** (a distant species used to root the tree).

## Species and data

All sequences are public and were downloaded from NCBI (RefSeq).

| Species | Accession | Length |
|---------|-----------|--------|
| Human (Homo sapiens) | NC_012920.1 | 16,569 bp |
| Chimpanzee (Pan troglodytes) | NC_001643.1 | 16,554 bp |
| Gorilla (Gorilla gorilla) | NC_001645.1 | 16,364 bp |
| Orangutan (Pongo pygmaeus) | NC_001646.1 | 16,389 bp |
| Gibbon (Hylobates lar) | NC_002082.1 | 16,472 bp |
| Mouse (Mus musculus), outgroup | NC_005089.1 | 16,299 bp |

## Tools used

| Tool | What it does |
|------|--------------|
| Biopython (Entrez) | Downloads sequences from NCBI |
| MAFFT | Aligns the sequences so similar regions line up |
| Biopython (Phylo) | Calculates distances and builds the tree |
| matplotlib | Draws the tree image |

## Pipeline steps

1. **Download** the 6 mitochondrial genomes (fetch_sequences.py)
2. **Align** them with MAFFT
3. **Calculate distances** between every pair of species (fraction of differing positions)
4. **Build the tree** with the Neighbor-Joining method and root it with Mouse (build_tree.py)

## How to run it

    python3 -m venv .venv
    source .venv/bin/activate
    pip install biopython matplotlib
    sudo apt install mafft
    python fetch_sequences.py
    mafft --auto data/sequences.fasta > results/aligned.fasta
    python build_tree.py

## Result

![Primate phylogenetic tree](results/tree.png)

## What does the tree show?

- **Human and Chimpanzee** are the closest pair, so they share the most recent common ancestor.
- **Gorilla** joins next, then **Orangutan**, then **Gibbon**.
- **Mouse** is far from all primates, as expected for an outgroup.

This matches the known evolutionary relationships of primates.

## Output files

| File | Meaning |
|------|---------|
| results/aligned.fasta | Aligned sequences |
| results/tree.nwk | Tree in Newick format (can be opened in other tree viewers) |
| results/tree.png | Tree image |

## Limitations and future improvements

- Only 6 species and a simple distance-based method (Neighbor-Joining) were used.
- Maximum likelihood tools such as IQ-TREE or RAxML, with bootstrap support values, would give a more reliable tree.
- Using only mitochondrial DNA shows the maternal lineage, not the whole genome history.

## Author

Vaishnavi Singoju, Bioinformatics Engineering student
