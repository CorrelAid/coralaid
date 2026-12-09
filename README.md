# CoralAid Project

[![CCDS](https://img.shields.io/badge/CCDS-Project%20template-328F97?logo=cookiecutter)](https://cookiecutter-data-science.drivendata.org/)
[![CorrelAid](https://img.shields.io/badge/CoralAid_Project-white?&logo=python)](https://correlaid.org/en/)
[![Zotero Library](https://img.shields.io/badge/Group_Library-white?logo=zotero&logoColor=red)](https://www.zotero.org/groups/6793832/coralaid_project/library)
[![prek](https://raw.githubusercontent.com/j178/prek/main/docs/assets/badge.svg)](https://github.com/j178/prek)

<!-- A short description of the project. -->

# Set up

```bash
git clone https://github.com/CorrelAid/coralaid.git
cd coralaid
uv sync
```

## To run your code in notebooks

Create a folder with your name in the `notebooks/` folder. For example `notebooks/diego/`

# Resources

- [Global Fishing Watch APIs](https://globalfishingwatch.org/our-apis/)
- [`#project-coralaid` Slack channel](https://correlaid.slack.com/archives/C0CHKR71AN7)
- [Initial research](https://docs.google.com/document/d/1DYaLD_Toh76GKT6VR60sCghaqqEtdXjMJpSIuBPASas/edit?tab=t.0#heading=h.ogj40ud31mb8)

# Project Organization

```
├── LICENSE            <- Open-source license if one is chosen
├── Makefile           <- Makefile with convenience commands like `make data` or `make train`
├── README.md          <- The top-level README for developers using this project.
├── data
│   ├── external       <- Data from third party sources.
│   ├── interim        <- Intermediate data that has been transformed.
│   ├── processed      <- The final, canonical data sets for modeling.
│   └── raw            <- The original, immutable data dump.
│
├── docs               <- A default mkdocs project; see www.mkdocs.org for details
│
├── models             <- Trained and serialized models, model predictions, or model summaries
│
├── notebooks          <- Jupyter notebooks. Naming convention is a number (for ordering),
│                         the creator's initials, and a short `-` delimited description, e.g.
│                         `1.0-jqp-initial-data-exploration`.
│
├── pyproject.toml     <- Project configuration file with package metadata for
│                         coralaid and configuration for tools like black
│
├── references         <- Data dictionaries, manuals, and all other explanatory materials.
│
├── reports            <- Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures        <- Generated graphics and figures to be used in reporting
│
├── requirements.txt   <- The requirements file for reproducing the analysis environment, e.g.
│                         generated with `pip freeze > requirements.txt`
│
├── setup.cfg          <- Configuration file for flake8
│
└── coralaid   <- Source code for use in this project.
    │
    ├── __init__.py             <- Makes coralaid a Python module
    │
    ├── config.py               <- Store useful variables and configuration
    │
    ├── dataset.py              <- Scripts to download or generate data
    │
    ├── features.py             <- Code to create features for modeling
    │
    ├── modeling
    │   ├── __init__.py
    │   ├── predict.py          <- Code to run model inference with trained models
    │   └── train.py            <- Code to train models
    │
    └── plots.py                <- Code to create visualizations
```

--------
