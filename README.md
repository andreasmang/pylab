# PYLAB

**An introduction to Python for scientific computing**

This repository holds Jupyter notebooks with short examples of how to use Python,
slides that go with them, and a set of practice problems. It starts with the basics of
the language, moves on to NumPy, SciPy, and Matplotlib, and ends with a few worked
applications, such as solving a partial differential equation and clustering data.

The material was written for a Python workshop at the Department of Mathematics of the
University of Houston in spring 2025.

## Getting set up

You only need to do this once.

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

| Notebook                                                    | Topic                                             |
|-------------------------------------------------------------|---------------------------------------------------|
| [`basic_operators`](notebooks/basic_operators.ipynb)        | arithmetic, comparison, logical, assignment, and bitwise operators |
| [`loops`](notebooks/loops.ipynb)                            | `for` and `while` loops, `break`, and `continue`  |
| [`dictionaries`](notebooks/dictionaries.ipynb)              | store and look up values by key                   |
| [`lambda_func`](notebooks/lambda_func.ipynb)                | short, unnamed functions                          |
| [`namespace_scope`](notebooks/namespace_scope.ipynb)        | where a variable is visible; the LEGB rule        |
| [`exception_handling`](notebooks/exception_handling.ipynb)  | catch and handle errors                           |
| [`classes_intro`](notebooks/classes_intro.ipynb)            | classes, objects, inheritance, and encapsulation  |

### Scientific computing

| Notebook                                                    | Topic                                             |
|-------------------------------------------------------------|---------------------------------------------------|
| [`numpy_intro`](notebooks/numpy_intro.ipynb)                | introduction to NumPy                             |
| [`numpy_linalg`](notebooks/numpy_linalg.ipynb)              | linear algebra with NumPy                         |
| [`matplotlib_intro`](notebooks/matplotlib_intro.ipynb)      | plotting with Matplotlib and Seaborn              |
| [`matplotlib_plotting_extended`](notebooks/matplotlib_plotting_extended.ipynb) | same examples as `matplotlib_intro`, with the plots saved |
| [`scipy_intro`](notebooks/scipy_intro.ipynb)                | curve fitting, integration, linear algebra, and statistics |

The Seaborn example in the two Matplotlib notebooks downloads a small data set, so you
need to be online to run it.

### Applications

| Notebook                                                         | Topic                                        |
|------------------------------------------------------------------|----------------------------------------------|
| [`solve_elliptic_pde_2d`](notebooks/solve_elliptic_pde_2d.ipynb) | solve an elliptic PDE with finite differences |
| [`kmeans_clustering`](notebooks/kmeans_clustering.ipynb)         | k-means clustering and the elbow method      |
| [`spectral_clustering`](notebooks/spectral_clustering.ipynb)     | clusters that k-means cannot separate        |
| [`tsp`](notebooks/tsp.ipynb)                                     | traveling salesman problem: brute force and nearest neighbor |
| [`visualize_3d_objects`](notebooks/visualize_3d_objects.ipynb)   | sphere, torus, Möbius strip, and the Stanford Bunny |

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

The other `.tex` files in `slides/` are the sections of `lec01.tex` and the template.
The PDFs are not part of the repository. To build them you need a LaTeX distribution:

```sh
cd slides
pdflatex lec01.tex
```

## Practice problems

[`assignments/assignments-1.tex`](assignments/assignments-1.tex) has problems on scope,
operators, lambda functions, numerical integration, exception handling, ill-conditioned
linear systems, and classes. To build the PDF, run `pdflatex assignments-1.tex` in the
`assignments` folder.

## Contact

Prof. Dr. Andreas Mang, <andreas.mang@tufts.edu>
