# comp-project

Overview
This project investigates whether machine learning can correctly and accurately classify astronomical objects using the observational dataset from the SDSDS17 stellar classification Dataset. The project compares traditional machine learning techniques and the neural network approaches taught later on using the same dataset. The aim is to determine how effectively these methods can distinguish between stars, galaxies and quasars based on their other measured properties or features.


what, where, and why?
1) What?
The dataset contains observations of astronomical objects collected by the Sloan Digital Sky Survey (SDSS). Each observation has measurements which include:

- Right Ascension (alpha)
- Declination (delta)
- Redshift
- u, g, r, i and z photometric magnitudes
- the classification (object class)
  
The target variable is the object class:
- Star
- Galaxy
- Quasar

2) Where?
The dataset was obtained from Kaggle and is based on data from the Sloan Digital Sky Survey (SDSS) of star classifications.


3) Why?
This dataset was chosen because it contains real astronomical observations found from the Sloan Digital Sky Survey (SDSS). The classification of stars, galaxies and quasars is important in modern astronomy as it allows astronomers to organise and analyse data, identify interesting objects, and investigate the structure and evolution of the Universe, where large sky surveys generate vast amounts of observational data that cannot be classified manually. The dataset contains a large number of observations and a range of physically meaningful features, including photometric magnitudes measured, u, g, r, i and z filters, as well as redshift information. The dataset was also selected because it is suitable for both traditional machine learning methods and neural network approaches. This makes it possible to compare different techniques using the same data and evaluate their relative strengths and weaknesses. Furthermore, the astrophysical context of the dataset provides an opportunity to combine machine learning with domain knowledge from astronomy.


Project Motivation
Modern astronomical surveys generate vast amounts of observational data, making the manual classification of celestial objects increasingly difficult and time consuming. Machine learning provides a powerful solution by identifying patterns within larger datasets and automatically classifying objects based on their observed properties. This project investigates whether machine learning can accurately distinguish between stars, galaxies and quasars using photometric measurements from the SDSS17 dataset.

This project looks to answer the following question:
Can machine learning accurately classify stars, galaxies and quasars using photometric measurements and redshift information?
A further aim is to compare the performance of traditional machine learning algorithms with neural networks when applied to the same dataset.

Repository Structure

Repository Structure
comp-project/
├── README.md
├── dependencies.txt
└── py/
    ├── functions.py
    ├── Q1_folder/
    │   └── Q1_notebook.ipynb
    ├── Q2_folder/
    │   └── Q2_notebook.ipynb
    └── Q3_folder/
        └── Q3_notebook.ipynb

README.md = Provides an overview of the project, dataset selection, motivation, repository structure and software requirements.

dependencies.txt = Lists the software packages and version information required to run the project.
functions.py = Contains any reusable functions used throughout the project.

Q1 Notebook = Introduces and explores the dataset using traditional machine learning techniques. This notebook includes data exploration, preprocessing, feature analysis and model evaluation

Q2 Notebook = Investigates the use of neural networks on the same dataset and compares performance against traditional machine learning approaches

Q3 Notebook = Examines an additional research question related to machine learning performance using the selected dataset.



