# comp-project


Stellar Classification Using Machine Learning

Overview

This project investigates whether machine learning can correctly and accurately classify astronomical objects using the observational dataset from the SDSS17 Stellar Classification Dataset.
The project compares traditional machine learning techniques and neural network approaches taught later in the course using the same dataset. The aim is to determine how effectively these methods can distinguish between stars, galaxies and quasars based on their other measured properties or features.
The project also investigates how class balance and training dataset size affect neural network performance.
Dataset: What, Where and Why?

What?
The dataset contains observations of astronomical objects collected by the Sloan Digital Sky Survey (SDSS). Each observation has measurements which include:
- Right Ascension (alpha)
- Declination (delta)
- Redshift
- u, g, r, i and z photometric magnitudes
- The classification (object class)
  
The target variable is the object class:
- Star
- Galaxy
- Quasar



Where?
The dataset was obtained from Kaggle and is based on data from the Sloan Digital Sky Survey (SDSS).
Dataset source: A potentially unsafe link has been removed




Why?
This dataset was chosen because it contains real astronomical observations from the Sloan Digital Sky Survey (SDSS). The classification of stars, galaxies and quasars is important in modern astronomy, as it allows astronomers to organise and analyse data, identify interesting objects, and investigate the structure and evolution of the Universe. Large sky surveys generate vast amounts of observational data that cannot easily be classified manually. The dataset contains a large number of observations and a range of physically meaningful features, including photometric magnitudes measured through the u, g, r, i and z filters, as well as redshift information. The dataset was also selected because it is suitable for both traditional machine learning methods and neural network approaches. This makes it possible to compare different techniques using the same data and evaluate their relative strengths and weaknesses. Furthermore, the astrophysical context of the dataset provides an opportunity to combine machine learning with domain knowledge from astronomy.


Project Motivation 

Modern astronomical surveys generate vast amounts of observational data, making the manual classification of celestial objects increasingly difficult and time-consuming. Machine learning provides a powerful solution by identifying patterns within large datasets and automatically classifying objects based on their observed properties. This project investigates whether machine learning can accurately distinguish between stars, galaxies and quasars using photometric measurements from the SDSS17 dataset. This project looks to answer the following question:

Can machine learning accurately classify stars, galaxies and quasars using photometric measurements and redshift information?

A further aim is to compare the performance of traditional machine learning algorithms with neural networks when applied to the same dataset.
The project investigates three main questions:

1. Q1: Traditional Machine Learning
How effectively can a Decision Tree classifier distinguish between stars, galaxies and quasars?

1. Q2: Neural Network Classification
How effectively can a neural network classify the same astronomical objects, and how does its performance compare with the Decision Tree?

1. Q3: Training Data Investigation
How do class balance and training dataset size affect neural network classification performance?
Repository Structure


The repository is organised as follows:

your-project/
├── README.md
├── dependencies.txt
└── py/
├── functions.py
├── Q1_folder/
│ └── Q1_notebook.ipynb
├── Q2_folder/
│ └── Q2_notebook.ipynb
└── Q3_folder/
└── Q3_notebook.ipynb

File Descriptions:

README.md: Provides an overview of the project, dataset selection, motivation, repository structure and software requirements.

dependencies.txt: Lists the software packages and version information required to run the project.

functions.py: Contains reusable functions used throughout the project.

Q1 Notebook: Introduces and explores the dataset using traditional machine learning techniques. This notebook includes data exploration, preprocessing, feature analysis, Decision Tree classification and model evaluation.

Q2 Notebook: Investigates the use of neural networks on the same dataset and compares their performance against traditional machine learning approaches.

Q3 Notebook: Examines how class balancing and training dataset size affect neural network classification performance using the selected dataset.



The notebooks are organised into three investigations:
- Q1: Traditional machine learning using a Decision Tree classifier.
- Q2: Neural network classification using a Multilayer Perceptron (MLP).
- Q3: Investigating the effects of class balancing and training dataset size on neural network performance.
Each notebook contains its own dataset-loading and analysis code.



Dependencies
The project uses Python and several libraries for dataset handling, visualisation and machine learning.
The main dependencies include:

- Python
- kagglehub
- pandas
- NumPy
- Matplotlib
- Seaborn
- scikit-learn
- PyTorch

The required packages and their versions are recorded in dependencies.txt.
These libraries are used to download and prepare the dataset, create visualisations, construct and train machine learning models, and evaluate classification performance.



Project Results

The Decision Tree classifier developed in Q1 achieved approximately 97% classification accuracy, demonstrating strong performance when distinguishing between stars, galaxies and quasars.

The Multilayer Perceptron neural network developed in Q2 achieved approximately 59.30% accuracy. Further investigation showed that the network predominantly predicted the majority Galaxy class, highlighting limitations in its ability to distinguish between all three astronomical classes.

Q3 investigated whether changing class balance and training dataset size affected neural network performance. The training-size investigation showed that increasing the amount of training data alone did not improve classification accuracy under the conditions tested.

These results demonstrate the importance of model selection, data preparation and evaluation when applying machine learning techniques to astronomical datasets.

