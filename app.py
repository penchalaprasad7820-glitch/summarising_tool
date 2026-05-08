from flask import Flask, render_template, request, jsonify
from summarizer import generate_summary

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    try:
        data = request.get_json()
        text = data.get('text', '')
        compression_ratio = float(data.get('compression_ratio', 0.3))
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
            
        summary = generate_summary(text, compression_ratio)
        
        return jsonify({
            'original_length': len(text),
            'summary_length': len(summary),
            'summary': summary
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
