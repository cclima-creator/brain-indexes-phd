# Riassunto Tecnico hctsa - Quantificare e Confrontare Serie Temporali (secondary summary)
- Not a paper: a short Italian technical summary, very probably written by the project author ("generated for academic use - PhD Neuroscience"), of Fulcher et al. 2013 (DOI 10.1098/rsif.2013.0048), Fulcher & Jones 2017 (DOI 10.1016/j.cels.2017.10.001) and Lubba et al. 2019, catch22 (Data Min Knowl Disc 33: 1821-1852, DOI 10.1007/s10618-019-00647-x).
- Drive: https://drive.google.com/file/d/1Ct17Jh3LHFg4LN9cwzfCYko_HSwwq4DX/view
- Type: summary (secondary source, author-written)
- Read: full (2 pages)

## Question
Summarize the hctsa idea and software and compare it with catch22 for practical use.

## Data and methods
Restates the data matrix (rows = series, columns = >9,000 operations), the feature families, the >38,000-series library, and the analysis questions (clustering rows/columns, nearest neighbours, regression, feature selection + linear SVM). Adds a hctsa vs catch22 table: hctsa MATLAB, >9,000 features, slow (hours), for exploration; catch22 Python/R/Julia/MATLAB, 22 features, seconds, for production pipelines.

## Main results
Repeats from the primary papers: C. elegans 5 strains 80% CV accuracy (chance 20%), 4,499 significant features (FDR q < 0.05); EEG seizure classification; heartbeat intervals.

## Claims about criticality / dynamics and the evidence behind them
None.

## Limitations and criticisms (checked against the primary papers)
- The 2017 software has 7,749 features, not ">9,000" (9,613 was the unrefined 2013 library).
- Speech: in 2013 the Parkinsonian-speech result is supervised (forward feature selection, 14% error), not "class structure revealed by unsupervised clustering".
- Listing heartbeat intervals and C. elegans movement under "applications to EEG and neuroscience" is loose; only the Bonn seizure EEG set is neural.
- GitHub repository named in the 2017 paper is github.com/benfulcher/hctsa (the summary gives hctsa-community/hctsa, which may be a later move; not verified here).
- catch22 details (22 features, languages, repository DynamicsAndNeuralSystems/catch22) come only from this summary; Lubba et al. 2019 was not read.
- Use the primary-paper notes (fulcher_2013_highly_comparative_tsa.md, fulcher_2017_hctsa_software.md) for citations, not this summary.

## Relevance to this project
Shows the author's intent to use hctsa/catch22 as a benchmark for the Chaos axis. Practical: catch22 (`pycatch22`) is the feasible option for 19 channels x epochs x subjects; hctsa for an exploratory run on region- or component-averaged signals.

## Key equations / definitions
None.

## Related papers cited that we should know
- Lubba CH et al. 2019, catch22 (DOI 10.1007/s10618-019-00647-x): should be read and noted (added to reading-log proposals).
