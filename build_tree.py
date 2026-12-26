import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from Bio import AlignIO, Phylo
from Bio.Phylo.TreeConstruction import DistanceCalculator, DistanceTreeConstructor

alignment = AlignIO.read("results/aligned.fasta", "fasta")
print("Alignment length:", alignment.get_alignment_length(), "columns")

calculator = DistanceCalculator("identity")
dm = calculator.get_distance(alignment)
print(dm)

tree = DistanceTreeConstructor().nj(dm)
tree.root_with_outgroup("Mouse")

Phylo.write(tree, "results/tree.nwk", "newick")

fig, ax = plt.subplots(figsize=(8, 5))
Phylo.draw(tree, axes=ax, do_show=False,
           label_func=lambda c: c.name if c.is_terminal() else None)
ax.set_title("Primate phylogenetic tree (mitochondrial genomes, Neighbor-Joining)")
plt.tight_layout()
plt.savefig("results/tree.png", dpi=200)
print("Saved results/tree.png and results/tree.nwk")
