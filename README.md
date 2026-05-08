# NeuralSumm - AI Text Summarizer

A modern, glassmorphism-styled web application for NLP-based Extractive Text Summarization. It takes a lengthy article and identifies the most relevant sentences using Natural Language Processing.

## Features

* **Extractive Summarization:** Uses NLTK (Natural Language Toolkit) to tokenize, calculate word frequencies, and score sentences.
* **Modern UI:** Vibrant dark-mode glassmorphism interface built with Vanilla CSS.
* **Adjustable Output:** A slider lets you control the length of the summary (e.g. 10% to 90% of the original text).
* **Word Counters:** Tracks word counts in real-time.
* **Copy to Clipboard:** 1-click copy feature.

## Setup Instructions

1. Install Python 3.
2. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Flask server:
   ```bash
   python app.py
   ```
4. Open your browser and navigate to `http://127.0.0.1:5000`

## How it works (Algorithm)

The NLP algorithm works in the following steps:
1. **Sentence Tokenization**: Splitting the large text into individual sentences.
2. **Word Tokenization & Cleaning**: Splitting text into words, removing punctuation, and filtering out common "stop words" (like "the", "is", "at").
3. **Word Frequencies**: Calculating the normalized frequency of each meaningful word.
4. **Sentence Scoring**: Scoring each sentence based on the frequencies of the words it contains.
5. **Selection**: Selecting the highest-scoring sentences based on the compression ratio, and sorting them back into their original chronological order.
