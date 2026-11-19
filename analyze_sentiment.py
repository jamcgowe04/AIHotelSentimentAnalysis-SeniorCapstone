import json
import os

import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv

# =========================
# Load environment variables from .env
# =========================
#load_dotenv()

# input_file = "data/customer_feedback_hotel_stays.csv"    
 
# # Read the original customer-feedback dataset.    
# df = pd.read_csv(input_file)
# print (df.head())
# print(df.info())

 
# =============================================================================
# FUNCTION: analyze_sentiment
# =============================================================================
def analyze_sentiment(client: OpenAI, comment: str) -> dict:
    """
    Sends one customer comment to GPT-5.5 and returns sentiment results.
 
    Args:
        client: Initialized OpenAI API client.
        comment: Customer feedback comment to analyze.
 
    Returns:
        A dictionary containing sentiment, confidence, and explanation.
    
    """
    prompt = f"""
    Analyze the sentiment of this hotel customer-feedback comment.
    
    Customer comment:
    "{comment}"
    
    Return ONLY valid JSON in this exact format:
    {{
    "sentiment": "Positive, Neutral, Negative, or Mixed",
    "confidence": 0.00,
    "explanation": "Short explanation of the sentiment"
    }}
    """
 
    response = client.responses.create(
        model="gpt-5.5",
        input=prompt
    )
 
    result = json.loads(response.output_text)

    # Check that all required fields are present.
    required_fields = ["sentiment", "confidence", "explanation"]

    for field in required_fields:
        if field not in result:
            raise ValueError(f"Missing required field: {field}")

    # Make sure the sentiment is one of our four categories.
    valid_sentiments = ["Positive", "Negative", "Neutral", "Mixed"]

    if result["sentiment"] not in valid_sentiments:
        raise ValueError("Invalid sentiment category returned.")

    # Make sure confidence is a number between 0 and 1.
    confidence = float(result["confidence"])

    if not 0 <= confidence <= 1:
        raise ValueError("Confidence must be between 0 and 1.")

    if not isinstance(result["explanation"], str):
        raise ValueError("Explanation must be text.")

    result["confidence"] = confidence

    return result


def analyze_reviews(dataframe: pd.DataFrame, client: OpenAI) -> pd.DataFrame:
    """
    Analyzes every customer comment in a DataFrame and returns
    the DataFrame with sentiment results added.
    """

    # Work with a copy so the original DataFrame is unchanged.
    dataframe = dataframe.copy()

    # Make sure the required review column exists.
    if "CustomerComments" not in dataframe.columns:
        raise ValueError("The CSV must contain a CustomerComments column.")

    # Create columns for the AI analysis.
    dataframe["Sentiment"] = ""
    dataframe["SentimentConfidence"] = float("nan")
    dataframe["SentimentExplanation"] = ""

    # Analyze each customer comment.
    for index, row in dataframe.iterrows():
        comment = row["CustomerComments"]

        print(f"Analyzing record {index + 1} of {len(dataframe)}...")

        if pd.isna(comment) or not str(comment).strip():
            dataframe.at[index, "Sentiment"] = "Skipped"
            dataframe.at[index, "SentimentExplanation"] = (
                "No Customer comment was provided"
            )
            continue
        comment = str(comment).strip()

        try:
            result = analyze_sentiment(client, comment)

            dataframe.at[index, "Sentiment"] = result["sentiment"]
            dataframe.at[index, "SentimentConfidence"] = result["confidence"]
            dataframe.at[index, "SentimentExplanation"] = result["explanation"]

        except Exception as error:
            print(f"Error processing record {index + 1}: {error}")
            dataframe.at[index, "Sentiment"] = "Error"
            dataframe.at[index, "SentimentExplanation"] = str(error)

    return dataframe

 
 
# =============================================================================
# FUNCTION: main
# =============================================================================

def main() -> None:
    """
    Reads a customer-feedback CSV, analyzes the comments,
    and saves the results to a new CSV file.
    """

    input_file = "data/stayinsight_sample_reviews.csv"
    output_file = "sample_feedback_with_sentiment_analysis.csv"

    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        raise EnvironmentError(
            "OPENAI_API_KEY is not set. Set it as an environment variable first."
        )

    client = OpenAI()

    # Read the original customer-feedback dataset.
    dataframe = pd.read_csv(input_file)

    # Analyze the reviews.
    results = analyze_reviews(dataframe, client)

    # Save the results.
    results.to_csv(output_file, index=False, encoding="utf-8-sig")

    print(f"\nAnalysis complete. Results saved to: {output_file}")


if __name__ == "__main__":
    main()
