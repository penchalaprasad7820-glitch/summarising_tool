import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
import heapq
import os

# Set a local path for nltk data within the project if needed, or use default
# downloading necessary NLTK datasets
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

def generate_summary(text, compression_ratio=0.3):
    """
    Summarize text using an extractive NLP approach.
    compression_ratio: the percentage of original sentences to keep.
    """
    if not text or len(text.strip()) == 0:
        return ""
        
    # Tokenize text into sentences
    sentences = sent_tokenize(text)
    
    # Calculate number of sentences to keep
    num_sentences = max(1, int(len(sentences) * compression_ratio))
    
    if len(sentences) <= num_sentences:
        return text
        
    # Tokenize words
    words = word_tokenize(text.lower())
    
    # Get english stopwords
    stop_words = set(stopwords.words('english'))
    
    # Calculate word frequencies (excluding stopwords and punctuation)
    word_frequencies = {}
    for word in words:
        if word.isalnum() and word not in stop_words:
            if word not in word_frequencies:
                word_frequencies[word] = 1
            else:
                word_frequencies[word] += 1
                
    if not word_frequencies:
        return text
        
    # Normalize frequencies by maximum frequency
    maximum_frequency = max(word_frequencies.values())
    for word in word_frequencies.keys():
        word_frequencies[word] = (word_frequencies[word] / maximum_frequency)
        
    # Calculate sentence scores based on word frequencies
    sentence_scores = {}
    for i, sentence in enumerate(sentences):
        sentence_words = word_tokenize(sentence.lower())
        # Avoid favoring excessively long sentences
        if len(sentence_words) < 30:
            for word in sentence_words:
                if word in word_frequencies:
                    if i not in sentence_scores:
                        sentence_scores[i] = word_frequencies[word]
                    else:
                        sentence_scores[i] += word_frequencies[word]
                        
    # Get top sentences
    # We use indices to maintain the chronological order of sentences in the final summary
    top_sentence_indices = heapq.nlargest(num_sentences, sentence_scores, key=sentence_scores.get)
    top_sentence_indices.sort()
    
    # Construct final summary
    summary = ' '.join([sentences[i] for i in top_sentence_indices])
    return summary
