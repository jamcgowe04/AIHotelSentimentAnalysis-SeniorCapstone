
import os
from io import BytesIO

import pandas as pd
from flask import Flask, render_template, request, flash, abort
from dotenv import load_dotenv
from openai import OpenAI

from analyze_sentiment import analyze_reviews


# Load environment variables.
load_dotenv()

from database import (
    init_db,
    save_analysis,
    get_all_analyses,
    get_analysis
)



app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "local-development-key")

# Limit uploads to 5 MB.
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
init_db()


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        # Check whether a file was uploaded.
        uploaded_file = request.files.get("file")

        if not uploaded_file or uploaded_file.filename == "":
            flash("Please select a CSV file.")
            return render_template("index.html")

        # Only accept CSV files.
        if not uploaded_file.filename.lower().endswith(".csv"):
            flash("Please upload a CSV file.")
            return render_template("index.html")

        try:
            # Read the uploaded CSV directly into a DataFrame.
            dataframe = pd.read_csv(BytesIO(uploaded_file.read()))

            # Check for the required review column.
            if "CustomerComments" not in dataframe.columns:
                flash("Your CSV must contain a CustomerComments column.")
                return render_template("index.html")

            if dataframe.empty:
                flash("The uploaded CSV does not contain any reviews.")
                return render_template("index.html")

            # Initialize the OpenAI client.
            if not os.getenv("OPENAI_API_KEY"):
                raise EnvironmentError("The API key is not configured.")

            client = OpenAI()

            # Analyze the uploaded reviews.
            results = analyze_reviews(dataframe, client)


            # Prepare results for the webpage.
            reviews = results[
                [
                    "CustomerComments",
                    "Sentiment",
                    "SentimentConfidence",
                    "SentimentExplanation",
                ]
            ].astype(object).where(pd.notna(results[
                [
                    "CustomerComments",
                    "Sentiment",
                    "SentimentConfidence",
                    "SentimentExplanation",
                ]
            ]),None).to_dict(orient="records")

            sentiment_categories = ["Positive", "Negative", "Neutral", "Mixed"]

            sentiment_counts = (
                results["Sentiment"]
                .value_counts()
                .reindex(sentiment_categories, fill_value=0)
                .to_dict()
            )

            total_uploaded = len(results)

            skipped_count = int(
                (results["Sentiment"] == "Skipped").sum()
            )

            error_count = int(
                (results["Sentiment"] == "Error").sum()
            )

            analyzed_count = sum(sentiment_counts.values())                    

            total_analyzed = sum(sentiment_counts.values())

            sentiment_percentages = {}

            for sentiment, count in sentiment_counts.items():
                if total_analyzed > 0:
                    percentage = round((count / total_analyzed)* 100, 1)
                else:
                    percentage = 0

                sentiment_percentages[sentiment] = percentage

            analysis_data = {
                "reviews": reviews,
                "total_reviews": len(reviews),
                "sentiment_counts": sentiment_counts,
                "sentiment_percentages": sentiment_percentages,
                "total_uploaded": total_uploaded,
                "analyzed_count": analyzed_count,
                "skipped_count": skipped_count,
                "error_count": error_count,
            }

            if analyzed_count > 0:
                analysis_id = save_analysis(
                    filename=uploaded_file.filename,
                    total_reviews=len(reviews),
                    results=analysis_data
                )

                app.logger.info(
                    f"Analysis saved successfully. ID: {analysis_id}"
                )

            return render_template(
                "results.html",
                **analysis_data
            )
            
        except Exception:
            app.logger.exception("Unable to process uploaded CSV.")
            flash("Something went wrong while processing the CSV. Please check the file and try again.")
            return render_template("index.html")

    return render_template("index.html")


# Display the analysis history.
@app.route("/history")
def history():

    analyses = get_all_analyses()

    return render_template(
        "history.html",
        analyses=analyses
    )


# Display a previously saved analysis.
@app.route("/history/<int:analysis_id>")
def view_analysis(analysis_id):

    analysis = get_analysis(analysis_id)

    if analysis is None:
        abort(404)

    return render_template(
        "results.html",
        **analysis["results"]
    )

if __name__ == "__main__":
    print("Running file:", os.path.abspath(__file__))
    print("Registered routes:", app.url_map)

    app.run(debug=True)