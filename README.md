

```markdown
# Play Tennis Predictor

A Python-based machine learning app that predicts whether to play tennis based on weather conditions.

## Features
- Predicts a "play tennis" decision using a trained ML model.
- Includes both training and application scripts for flexibility.
- Contains a simple web interface (via HTML templates) for user interaction.

## Project Structure
```

Play\_Tennis\_Predictor/
│
├── app.py                          # Main web application script
├── train.py                        # Script to train and evaluate the model
├── play\_tennis\_dataset.csv        # Dataset containing weather and play data
├── model.pkl                       # Trained prediction model
├── encoder.pkl                     # Data encoder for categorical inputs
├── templates/                      # HTML templates for the web interface
├── requirements.txt                # Required Python packages
└── README.md                       # Project documentation

````

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/praveena-vidhyaprakash/Play_Tennis_Predictor-.git
   cd Play_Tennis_Predictor-
````

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the application**:

   ```bash
   python app.py
   ```

   Then open your browser and navigate to the local server (likely at `http://127.0.0.1:5000`) to interact with the web interface.

2. **Train the model** yourself (optional):

   ```bash
   python train.py
   ```

## Example Output

![Play Tennis Predictor Output]

<img width="835" height="479" alt="image" src="https://github.com/user-attachments/assets/0951331a-f251-42bd-b96e-589618248bf7" />




## Conclusion

This project is an excellent introductory machine learning application—showcasing end-to-end functionality from data encoding to web-based prediction. You'll practice working with datasets, training models, and building simple user interfaces. It’s a perfect starting point for beginners eager to see how ML models run in real-world scenarios.

::contentReference[oaicite:0]{index=0}
```
