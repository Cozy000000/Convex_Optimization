from pathlib import Path

import nbformat


def test_notebooks_are_valid_v4_documents():
    notebooks = sorted(Path("notebooks").glob("*.ipynb"))
    assert notebooks
    for path in notebooks:
        notebook = nbformat.read(path, as_version=4)
        nbformat.validate(notebook)
        assert any(cell.cell_type == "code" for cell in notebook.cells)

