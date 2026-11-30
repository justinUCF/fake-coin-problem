# The Fake Coin Problem
**Authors:** Giorgio Miguel Torregrosa and Justin Gamboa

**Course:** COT5405 - Design and Analysis of Algorithms

## Overview
This project simulates the Fake Coin Problem identifying a single fake coin among N identical weighted coins using two approaches: **Brute Force** and **Divide & Conquer**. 

## Requirements
- Python 3.12+
- Packages listed in `requirements.txt` (numpy, scipy, matplotlib)

Install the packages:

```bash
pip install -r requirements.txt
```

## How to Run
From the project root:

```bash
python src/main.py
```

### Modes
Select a mode using the --mode flag (default: simulation):

```bash
python src/main.py --mode simulation

python src/main.py --mode experiment
```

|Mode|Description|
|-|-|
|simulation|Runs a quick smoke test starting at a user-specified coin count, incrementing by 2,048 coins over 10 iterations with 5 runs each|
|experiment|Runs both algorithms 1,000 times at each of 14 coin counts (1,000 to 27,000), removes outliers, and computes the hidden constants for the predicted running times|
