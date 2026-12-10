# StayInsight — AI-Powered Hotel Sentiment Analysis Dashboard

## Project Overview

StayInsight is an AI-powered web application designed to analyze hotel customer feedback and transform written reviews into meaningful, organized insights. Users can upload CSV files containing hotel reviews, receive automated sentiment classifications, explore individual customer comments, and visualize overall customer satisfaction through an interactive dashboard.

The application also maintains an analysis history, allowing users to revisit previously analyzed datasets without having to upload their files or repeat the analysis process.


## Project Objectives

- Simplify the process of analyzing hotel customer feedback.
- Automate sentiment classification using artificial intelligence.
- Present customer feedback through an organized and interactive dashboard.
- Help users identify positive and negative patterns in guest experiences.
- Store completed analyses for future reference.
- Provide an accessible alternative to manually reviewing large collections of customer feedback.

## Key Features

### CSV File Upload

Users can upload CSV files containing hotel customer reviews directly through the web interface.

The application validates uploaded files to ensure they meet the required format before beginning the analysis process.

- CSV file validation
- Maximum upload size of 5 MB
- Required `CustomerComments` column
- Empty dataset detection
- Error handling and user notifications

### AI-Powered Sentiment Analysis

StayInsight utilizes the OpenAI API to evaluate individual customer reviews and classify them into four sentiment categories:

| Sentiment | Description |
|---|---|
| Positive | Feedback expressing satisfaction or a favorable experience. |
| Negative | Feedback expressing dissatisfaction or an unfavorable experience. |
| Neutral | Feedback without a strong positive or negative opinion. |
| Mixed | Feedback containing both positive and negative experiences. |

Each successfully analyzed review includes:

- Sentiment classification
- AI-generated confidence score
- Explanation supporting the classification

The application also identifies skipped reviews and reviews that encounter processing errors.

### Interactive Results Dashboard

The results dashboard presents analyzed customer feedback through a structured visual interface.

Dashboard components include:

- Individual customer review analysis
- Color-coded sentiment classifications
- AI confidence scores
- AI-generated explanations
- Interactive sentiment distribution chart
- Sentiment insights
- Summary statistics
- Review processing statistics

The dashboard uses a dark navy color scheme with purple accents and responsive layouts to provide a consistent user experience.

### Review Filtering and Keyword Search

Users can explore analyzed customer feedback through interactive filtering and search functionality.

Available filtering options include:

- All Reviews
- Positive
- Negative
- Neutral
- Mixed
- Skipped
- Error

The keyword search feature allows users to locate specific customer comments and AI-generated explanations. The displayed review count updates automatically based on the selected filters.

### Analysis History

StayInsight automatically saves analyses containing successfully processed reviews to a SQLite database.

The Analysis History page allows users to:

- View previously completed analyses.
- Identify datasets by their original filenames.
- View analysis dates and review counts.
- Review sentiment breakdowns.
- Reopen previously generated results without repeating AI analysis.

Saved analyses are displayed in reverse chronological order, with the most recent analysis appearing first.

The current implementation operates as a shared demonstration environment rather than a private, account-based system.

### Loading Status Indicator

A loading overlay provides visual feedback while uploaded files are being processed.

The overlay appears when a user submits a CSV file and remains visible while the application performs sentiment analysis and prepares the results.

This improves the user experience by communicating that the application is actively processing the request and helps prevent repeated submissions.

### Responsive User Interface

StayInsight includes a consistent interface across its primary pages:

- Overview
- Analysis Results
- Analysis History

The application includes responsive layouts, persistent desktop sidebar navigation, scrollable review tables, organized dashboard panels, and color-coded visual elements.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming and application logic |
| Flask | Web application framework and routing |
| OpenAI API | AI-powered sentiment classification |
| Pandas | CSV processing and data manipulation |
| SQLite | Storage and retrieval of completed analyses |
| HTML | Webpage structure |
| CSS | Interface styling and responsive design |
| JavaScript | Interactive frontend functionality |
| Chart.js | Sentiment distribution visualization |
| Python-dotenv | Environment variable management |
| Gunicorn | Production web server |
| Git and GitHub | Version control and source code management |
| Render | Web application hosting |

## Project Structure

```text
StayInsight/
│
├── app.py
├── analyze_sentiment.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── data/
│   ├── stayinsight_sample_reviews.csv
│   └── stayinsight.db
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    ├── index.html
    ├── results.html
    └── history.html
```

The `.env` and `stayinsight.db` files are local files and are excluded from the public GitHub repository.

## File Breakdown

### `app.py`

The main Flask application responsible for connecting the frontend interface, sentiment analysis functionality, and database.

Responsibilities include:

- Initializing the Flask application.
- Loading environment variables.
- Initializing the SQLite database.
- Managing application routes.
- Receiving and validating uploaded CSV files.
- Processing CSV data using Pandas.
- Connecting to the OpenAI API.
- Executing sentiment analysis.
- Calculating sentiment totals and percentages.
- Tracking successfully analyzed, skipped, and failed reviews.
- Saving analysis results to the database.
- Retrieving previously saved analyses.
- Rendering application templates.
- Handling application errors.

### `analyze_sentiment.py`

The core artificial intelligence and sentiment analysis component of StayInsight.

Responsibilities include:

- Sending individual customer reviews to the OpenAI API.
- Classifying reviews into sentiment categories.
- Generating confidence scores.
- Providing explanations for sentiment classifications.
- Processing customer reviews within a dataset.
- Handling empty reviews and analysis errors.
- Returning structured analysis results to the Flask application.

This file separates the sentiment analysis logic from the web application, improving code organization and maintainability.

### `database.py`

Manages the application's SQLite database and persistent analysis history.

Responsibilities include:

- Establishing database connections.
- Creating the database and required table.
- Saving completed sentiment analyses.
- Assigning unique identifiers to saved analyses.
- Recording analysis filenames and timestamps.
- Storing complete analysis results in JSON format.
- Retrieving all previously saved analyses.
- Retrieving individual analyses by their unique identifiers.

The database allows previously completed results to be displayed without making additional OpenAI API requests.

### `templates/index.html`

The main landing page and CSV upload interface.

Responsibilities include:

- Displaying the StayInsight welcome page.
- Providing application navigation.
- Presenting the CSV upload form.
- Displaying file upload requirements.
- Showing validation and error messages.
- Providing the loading overlay during analysis.

### `templates/results.html`

Displays the results of a newly completed or previously saved sentiment analysis.

Responsibilities include:

- Presenting individual customer reviews.
- Displaying sentiment classifications and confidence scores.
- Displaying AI-generated explanations.
- Providing sentiment filtering and keyword search controls.
- Displaying the sentiment distribution chart.
- Presenting sentiment insights and summary statistics.
- Displaying review processing statistics.

This template is reused when viewing saved analyses from the Analysis History page.

### `templates/history.html`

Displays previously saved sentiment analyses retrieved from the SQLite database.

Responsibilities include:

- Displaying the total number of saved analyses.
- Listing previously analyzed datasets.
- Displaying filenames and analysis dates.
- Presenting review counts and sentiment breakdowns.
- Providing navigation to individual saved analyses.
- Displaying an empty-state message when no analyses have been saved.

### `static/style.css`

Contains the visual styling and layout definitions for the entire application.

Responsibilities include:

- Dark navy and purple color theme.
- Sidebar navigation and footer styling.
- Responsive page layouts.
- CSV upload interface.
- Loading overlay and spinner animation.
- Dashboard panels and summary cards.
- Scrollable customer review tables.
- Color-coded sentiment badges.
- Search and filtering controls.
- Analysis History cards.
- Buttons, spacing, typography, and hover effects.

### `static/script.js`

Manages interactive functionality within the web application.

Responsibilities include:

- Initializing the Chart.js sentiment distribution chart.
- Retrieving sentiment data provided by Flask.
- Filtering customer reviews by sentiment.
- Searching customer feedback and AI explanations.
- Updating the displayed review count.
- Activating the loading overlay during file submission.
- Helping prevent repeated analysis submissions.

### `data/stayinsight_sample_reviews.csv`

Contains fictional hotel customer reviews used for testing and demonstrating the application.

The sample dataset allows users to explore StayInsight without exposing actual customer information.

### `data/stayinsight.db`

The SQLite database generated automatically when the application initializes.

The database stores:

- Unique analysis identifiers
- Original CSV filenames
- Analysis timestamps
- Total review counts
- Individual review results
- Sentiment classifications
- Confidence scores
- AI-generated explanations
- Summary and processing statistics

This file is excluded from version control.

### `requirements.txt`

Lists the external Python dependencies required to run the application.

```text
flask
pandas
openai
python-dotenv
gunicorn
```

SQLite is included in Python's standard library and does not require a separate installation.

### `.env`

Stores private environment variables required by the application.

Example configuration:

```env
OPENAI_API_KEY=your_openai_api_key
FLASK_SECRET_KEY=your_flask_secret_key
```

An optional `DATABASE_PATH` variable can also be configured to specify an alternative database storage location.

This file must not be uploaded to GitHub or shared publicly.

### `.gitignore`

Prevents sensitive, unnecessary, and automatically generated files from being included in the GitHub repository.

Excluded files include:

- Environment variables and API credentials
- Python virtual environments
- Python cache files
- Generated analysis output files
- SQLite database files
- Local development configuration files

### `README.md`

Provides project documentation, including the application overview, features, technology stack, file structure, installation instructions, and future development opportunities.

## Application Workflow

1. The user opens the StayInsight web application.
2. The user selects and uploads a CSV file containing hotel customer reviews.
3. Flask validates the uploaded file and required data column.
4. The loading overlay provides feedback while processing takes place.
5. Pandas reads and prepares the customer review data.
6. The sentiment analysis program submits individual reviews to the OpenAI API.
7. The AI returns sentiment classifications, confidence scores, and explanations.
8. Flask calculates sentiment totals, percentages, and processing statistics.
9. Analyses containing successfully processed reviews are saved to the SQLite database.
10. The results dashboard displays the completed analysis.
11. Users can revisit saved results through the Analysis History page.

## Application Routes

| Route | Method | Description |
|---|---|---|
| `/` | GET | Displays the main upload interface. |
| `/` | POST | Processes uploaded CSV files and performs sentiment analysis. |
| `/history` | GET | Displays previously saved analyses. |
| `/history/<analysis_id>` | GET | Retrieves and displays an individual saved analysis. |

## Installation and Setup

### Prerequisites

- Python 3
- Git
- OpenAI API key
- Internet connection for AI analysis and Chart.js

### 1. Clone the Repository

```bash
git clone https://github.com/jamcgowe04/AIHotelSentimentAnalysis-SeniorCapstone.git
```

### 2. Navigate to the Project Directory

```bash
cd AIHotelSentimentAnalysis-SeniorCapstone
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the main project directory.

```env
OPENAI_API_KEY=your_openai_api_key
FLASK_SECRET_KEY=your_flask_secret_key
```

A Flask secret key can be generated using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 6. Run the Application

```bash
python app.py
```

Open the following address in a web browser:

```text
http://127.0.0.1:5000/
```

The SQLite database will be initialized automatically when the application starts.

## CSV File Requirements

Uploaded CSV files must contain a column named `CustomerComments`.

Example:

```csv
CustomerComments
"The room was spotless and the staff were welcoming."
"The air conditioner was noisy throughout the night."
"The hotel was average and met my expectations."
"The room was comfortable but the parking fee was too high."
```

Additional columns may be included in the dataset, but the sentiment analysis focuses on the `CustomerComments` column.

A fictional sample dataset is included in the project's `data` directory.

## Deployment

StayInsight uses Render as its web hosting platform and GitHub for source code management.

The application can be deployed using Gunicorn as its production web server.

Build command:

```bash
pip install -r requirements.txt
```

Example start command:

```bash
gunicorn --timeout 120 app:app
```

Required production environment variables:

- `OPENAI_API_KEY`
- `FLASK_SECRET_KEY`

Persistent database storage must be configured in the hosting environment to ensure saved analyses remain available across application restarts and redeployments.

## Security and Data Privacy

StayInsight implements several basic security and data management practices:

- API credentials are stored in environment variables.
- Sensitive configuration files are excluded from version control.
- Uploaded files are validated before processing.
- File uploads are limited to 5 MB.
- Database queries use parameterized statements.
- Customer review text is processed through the OpenAI API.
- Local database files are excluded from the public repository.

The current version is intended for demonstration purposes using fictional hotel customer feedback.

Because analysis history is shared among visitors, confidential or personally identifiable customer information should not be uploaded.

## Current Limitations

- The application currently supports CSV uploads only.
- Uploaded datasets must contain the required `CustomerComments` column.
- Sentiment analysis requires an active internet connection and a valid OpenAI API key.
- Larger datasets may require additional processing time.
- AI-generated classifications and confidence scores may not always accurately reflect customer intent.
- Analysis history is shared rather than separated by individual user accounts.
- Persistent storage must be configured for reliable long-term database retention in production.
- The application does not currently integrate directly with hotel booking or review platforms.

## Future Development

Potential improvements for future versions of StayInsight include:

- Individual user accounts and private analysis histories
- User authentication and authorization
- Analysis history search and filtering
- Deleting and managing saved analyses
- Downloadable sentiment analysis reports
- CSV export functionality
- AI-powered identification of recurring customer feedback themes
- Comparisons between multiple hotel datasets
- Historical sentiment trends
- Improved processing performance for larger datasets
- More detailed analysis progress indicators
- Integration with hotel review platforms

## Project Development

StayInsight originated as a Python-based sentiment analysis program that processed hotel customer feedback using artificial intelligence.

The project has since evolved into a full-stack web application incorporating backend development, frontend design, artificial intelligence, data visualization, database management, and web deployment.

The development process demonstrates how an existing programming solution can be expanded into an interactive and accessible information product.

## Author

**Jacob McGowen**

Bachelor of Science in Computing Applications  
Texas Tech University

Developed as a Senior Capstone Project.

GitHub: [jamcgowe04](https://github.com/jamcgowe04)

## Acknowledgments

- Texas Tech University
- OpenAI
- Flask
- Pandas
- Chart.js
- SQLite
- Render