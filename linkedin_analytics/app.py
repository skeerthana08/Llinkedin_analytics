from flask import Flask, render_template, send_file
import numpy as np
import matplotlib.pyplot as plt
import io

app = Flask(__name__)

days_last_month = np.arange(1, 31)  # 30 days
views_last_month = np.random.randint(50, 150, size=30)  # Random views between 50-150

days_this_month = np.arange(1, 29)  # Assume 28 days so far
views_this_month = np.random.randint(70, 200, size=28)  # Random views between 70-200

# Function to generate analytics graph
def generate_graph():
    plt.figure(figsize=(8, 5))
    plt.plot(days_last_month, views_last_month, marker='o', linestyle='-', label='Last Month')
    plt.plot(days_this_month, views_this_month, marker='s', linestyle='--', label='This Month', color='red')
    
    plt.xlabel('Days')
    plt.ylabel('Profile Views')
    plt.title('LinkedIn Profile Views - Last Month vs This Month')
    plt.legend()
    plt.grid(True)
    
    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    plt.close()
    return img

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

@app.route('/graph')
def graph():
    img = generate_graph()
    return send_file(img, mimetype='image/png')

if __name__ == '__main__':
    app.run(debug=True)
