# PYLAB

**An introduction to Python for scientific computing**

This repository holds Jupyter notebooks with short examples of how to use Python,
slides that go with them, and a set of practice problems. It starts with the basics of
the language, moves on to NumPy, SciPy, and Matplotlib, and ends with a few worked
applications, such as solving a partial differential equation and clustering data.

The material was written for a Python workshop at the Department of Mathematics of the
University of Houston in spring 2025.

## Getting set up

You only need to do this once. If you want to run the notebooks in Google Colab, you can
skip this section.

1. Download Python from <https://www.python.org/downloads/>.
2. Get the code, either with Git or by clicking `Code` and then `Download ZIP` above:

   ```sh
   git clone https://github.com/andreasmang/pylab.git
   cd pylab
   ```

3. Optional, but recommended: create a virtual environment, so that the packages do not
   interfere with other Python projects.

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, type `.venv\Scripts\activate` instead of the second line. You need to
   activate the environment again each time you open a new terminal.

4. Install the packages:

   ```sh
   python3 -m pip install --upgrade pip
   python3 -m pip install -r requirements.txt
   ```

On Windows, type `python` instead of `python3`.

The packages are `jupyter`, `numpy`, `scipy`, `matplotlib`, `seaborn`, `scikit-learn`,
and `trimesh`.

## Running the notebooks

### In your browser, with nothing installed

Click the `Colab` link next to a notebook [below](#notebooks) to open it in
[Google Colab](https://colab.research.google.com). You need a Google account to run the
code. Your changes are not saved unless you choose `File` and then
`Save a copy in Drive`.

### On your computer

Start Jupyter from the `pylab` folder:

```sh
jupyter notebook
```

This opens a page in your browser. Go to `notebooks`, open one, and run it cell by cell
with `Shift` + `Enter`. Change the code and run it again to see what happens; you cannot
break anything.

## What is in it

| Folder         | What is in it                                          |
|----------------|--------------------------------------------------------|
| `notebooks/`   | Jupyter notebooks, listed below                        |
| `slides/`      | LaTeX source of the slides                             |
| `assignments/` | LaTeX source of the practice problems                  |
| `scripts/`     | stand-alone Python scripts                             |
| `data/`        | the Stanford Bunny, used in `visualize_3d_objects`     |

## Notebooks

If you are new to Python, work through the first two tables from top to bottom. The
applications do not depend on each other.

### Python basics

| Notebook                                                    | Topic                                             | Run it |
|-------------------------------------------------------------|---------------------------------------------------|--------|
| [`python_basics`](notebooks/python_basics.ipynb)            | variables, strings, lists, conditionals, and functions | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/python_basics.ipynb) |
| [`basic_operators`](notebooks/basic_operators.ipynb)        | arithmetic, comparison, logical, assignment, and bitwise operators | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/basic_operators.ipynb) |
| [`loops`](notebooks/loops.ipynb)                            | `for` and `while` loops, `break`, and `continue`  | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/loops.ipynb) |
| [`dictionaries`](notebooks/dictionaries.ipynb)              | store and look up values by key                   | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/dictionaries.ipynb) |
| [`lambda_func`](notebooks/lambda_func.ipynb)                | short, unnamed functions                          | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/lambda_func.ipynb) |
| [`namespace_scope`](notebooks/namespace_scope.ipynb)        | where a variable is visible; the LEGB rule        | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/namespace_scope.ipynb) |
| [`exception_handling`](notebooks/exception_handling.ipynb)  | catch and handle errors                           | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/exception_handling.ipynb) |
| [`classes_intro`](notebooks/classes_intro.ipynb)            | classes, objects, inheritance, and encapsulation  | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/classes_intro.ipynb) |

### Scientific computing

| Notebook                                                    | Topic                                             | Run it |
|-------------------------------------------------------------|---------------------------------------------------|--------|
| [`numpy_intro`](notebooks/numpy_intro.ipynb)                | arrays, slicing, broadcasting, and random numbers | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/numpy_intro.ipynb) |
| [`numpy_linalg`](notebooks/numpy_linalg.ipynb)              | linear systems, conditioning, eigenvalues, SVD, and least squares | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/numpy_linalg.ipynb) |
| [`matplotlib_intro`](notebooks/matplotlib_intro.ipynb)      | plotting with Matplotlib and Seaborn              | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/matplotlib_intro.ipynb) |
| [`matplotlib_plotting_extended`](notebooks/matplotlib_plotting_extended.ipynb) | log scales, functions of two variables, error bars, and saving figures | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/matplotlib_plotting_extended.ipynb) |
| [`scipy_intro`](notebooks/scipy_intro.ipynb)                | curve fitting, integration, linear algebra, and statistics | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/scipy_intro.ipynb) |

### Applications

| Notebook                                                         | Topic                                        | Run it |
|------------------------------------------------------------------|----------------------------------------------|--------|
| [`solve_elliptic_pde_2d`](notebooks/solve_elliptic_pde_2d.ipynb) | solve an elliptic PDE with finite differences | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/solve_elliptic_pde_2d.ipynb) |
| [`kmeans_clustering`](notebooks/kmeans_clustering.ipynb)         | k-means clustering and the elbow method      | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/kmeans_clustering.ipynb) |
| [`spectral_clustering`](notebooks/spectral_clustering.ipynb)     | clusters that k-means cannot separate        | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/spectral_clustering.ipynb) |
| [`tsp`](notebooks/tsp.ipynb)                                     | traveling salesman problem: brute force and nearest neighbor | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/tsp.ipynb) |
| [`visualize_3d_objects`](notebooks/visualize_3d_objects.ipynb)   | sphere, torus, Möbius strip, and the Stanford Bunny | [Colab](https://colab.research.google.com/github/andreasmang/pylab/blob/main/notebooks/visualize_3d_objects.ipynb) |

There is also a script that sorts a list with bubble sort:

```sh
python3 scripts/bubble_sort.py
```

## Slides

| File        | Topic                                                                  |
|-------------|------------------------------------------------------------------------|
| `lec01.tex` | introduction to Python, from the basics to NumPy, SciPy, and Matplotlib |
| `lec02.tex` | solving a 2D elliptic PDE with finite differences                      |
| `lec03.tex` | k-means clustering                                                     |
| `lec04.tex` | spectral clustering                                                    |
| `lec05.tex` | the traveling salesman problem                                         |
| `lec06.tex` | bubble sort                                                            |

The other `.tex` files in `slides/` are the sections of `lec01.tex`, the template, and
`author.tex`, which has the name, affiliation, and contact information for all lectures.

The PDFs are not part of the repository. To build them, you need a LaTeX distribution
with `latexmk`, such as [TeX Live](https://tug.org/texlive/) or MacTeX:

```sh
cd slides
make              # build all lectures
make lec01.pdf    # build one lecture
make view L=lec01 # build one lecture and open it
make clean        # delete auxiliary files
```

The plots in `slides/figures/` come from `slides/figures.py`. To create them again, run
`make figures`. This needs the Python packages from above.

## Practice problems

[`assignments/assignments-1.tex`](assignments/assignments-1.tex) has problems on scope,
operators, lambda functions, numerical integration, exception handling, ill-conditioned
linear systems, and classes. To build the PDF, run `make` in the `assignments` folder.

## Contact

Prof. Dr. Andreas Mang, <andreas.mang@tufts.edu>
