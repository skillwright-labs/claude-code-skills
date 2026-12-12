---
name: jupyter-notebooks
description: Create, clean up, debug and convert Jupyter notebooks (.ipynb). Covers reading and editing notebook JSON safely, restart-and-run-all reproducibility, kernel and environment problems, widget and plotting issues, executing notebooks headlessly with nbconvert or papermill, clearing outputs for git, and turning notebooks into scripts or reports. Use when the user works with Jupyter, JupyterLab, VS Code notebooks, Google Colab or .ipynb files.
---

# Jupyter Notebooks

## Editing notebooks safely

- An `.ipynb` file is JSON: `cells` (each with `cell_type`, `source`, `outputs`, `execution_count`, `metadata`), plus notebook `metadata` (kernelspec) and `nbformat`. Edit with a notebook-aware tool (NotebookEdit if available, or `nbformat` in Python), not by hand-editing JSON text.
- Keep cells short and in logical order: imports → config/parameters → load data → transform → analyze → visualize → conclusions.
- Use markdown cells to state the question and explain results. A notebook is a document.

```python
import nbformat
nb = nbformat.read("analysis.ipynb", as_version=4)
nb.cells.insert(0, nbformat.v4.new_markdown_cell("# Sales analysis\nQuestion: ..."))
nbformat.write(nb, "analysis.ipynb")
```

## Reproducibility (the #1 notebook problem)

- Hidden state: cells run out of order, variables from deleted cells still in memory. The fix is **Restart kernel & Run All**; a notebook that fails that is broken.
- Look for: `execution_count` values out of order, variables used before they're defined, hard-coded absolute paths, missing random seeds, data downloaded manually.
- Pin dependencies (`requirements.txt` / `environment.yml`) and record the Python version.

## Run headlessly

```bash
jupyter nbconvert --to notebook --execute analysis.ipynb --output analysis.out.ipynb
jupyter nbconvert --to html analysis.out.ipynb          # shareable report
jupyter nbconvert --to script analysis.ipynb             # .py file
papermill input.ipynb output.ipynb -p start_date 2026-01-01   # parameterized runs
```
For papermill, one cell holding the default values must carry the tag `parameters` (JupyterLab: property inspector → Cell tags; VS Code: "Add Cell Tag"; or `cell.metadata["tags"] = ["parameters"]` via nbformat). Pass `-k <kernel>` if the notebook's kernelspec doesn't exist on the machine running it (e.g. CI).
Use `--ExecutePreprocessor.timeout=600` for slow cells.

## Common problems

- **ModuleNotFoundError despite `pip install`**: the kernel uses a different Python. Install into the kernel with `%pip install pkg` inside the notebook, then restart the kernel. Or register the venv as a kernel: activate it, `pip install ipykernel`, then `python -m ipykernel install --user --name myenv --display-name "Python (myenv)"`.
- **Kernel dies**: usually out of memory. Load fewer columns/rows (`usecols`, `nrows`, chunks), use smaller dtypes, delete large intermediates and `gc.collect()`.
- **Plots don't show**: in classic Jupyter add `%matplotlib inline`; for interactive plots use `%matplotlib widget` (needs `ipympl`). In VS Code, check the selected kernel.
- **Widgets show as text**: install/enable `ipywidgets` in the same environment as JupyterLab.
- **Autoreload own modules**: `%load_ext autoreload` then `%autoreload 2`.
- **Colab**: files in `/content` disappear when the runtime resets; save to Drive or download results.

## Git and sharing

- Clear outputs before committing (`jupyter nbconvert --clear-output --inplace nb.ipynb`, or install the `nbstripout` git filter once per repo with `nbstripout --install`), unless outputs are the point.
- Diff notebooks with `nbdime` (`nbdiff`; run `nbdime config-git --enable` to make `git diff` use it) instead of raw JSON diffs.
- Never leave API keys or credentials in cells or outputs; load them from environment variables.

## From notebook to production

Move stable code into `.py` modules with functions and tests; keep the notebook for exploration and the narrative. Use `jupytext --set-formats ipynb,py:percent nb.ipynb` to pair a notebook with a `.py` file if the team prefers code review on scripts.
