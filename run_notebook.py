"""Fix Colab-specific cells in notebook.ipynb and execute it locally."""
import nbformat
from nbclient import NotebookClient

PATH = "notebook.ipynb"
nb = nbformat.read(PATH, as_version=4)

# Colab-only / encoding fixes
nb.cells[0].source = "%pip -q install duckdb pandas numpy"
nb.cells[1].source = "## Setup: generate the O2C data and load it into DuckDB"
nb.cells[3].source = "# Summary"

NotebookClient(nb, timeout=600, kernel_name="python3").execute()
nbformat.write(nb, PATH)

for c in nb.cells:
    if c.cell_type == "code":
        for o in c.outputs:
            print(o.get("text") or o.get("evalue") or "")
