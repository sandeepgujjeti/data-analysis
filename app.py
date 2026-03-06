from flask import Flask, render_template, request
import pandas as pd
import matplotlib
matplotlib.use('Agg')   # Fix for server plotting
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
PLOT_FOLDER = "static/plots"

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['PLOT_FOLDER'] = PLOT_FOLDER

# Create folders if not exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PLOT_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():

    summary = None
    plot_path = None

    if request.method == "POST":

        file = request.files.get("file")

        if file and file.filename.endswith(".csv"):

            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            # Load dataset
            df = pd.read_csv(filepath)

            # Dataset summary
            summary = df.describe().to_html(classes="table table-bordered")

            # Create visualization
            plt.figure(figsize=(8,5))
            df.hist(figsize=(10,6))
            plt.tight_layout()

            plot_path = os.path.join(app.config['PLOT_FOLDER'], "plot.png")
            plt.savefig(plot_path)
            plt.close()

            plot_path = "/static/plots/plot.png"

    return render_template("index.html", summary=summary, plot_path=plot_path)


if __name__ == "__main__":
    app.run(debug=True)