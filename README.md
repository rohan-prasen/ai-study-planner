# AI Study Planner

An intelligent study planning application that uses machine learning to predict optimal study hours based on subject difficulty and urgency. The application learns from your study patterns and provides personalized recommendations to help you manage your study time more effectively.

## Features

- **Study Record Management**: Track your study sessions with subject name, difficulty level, urgency, and actual hours spent
- **Machine Learning Predictions**: Uses linear regression to predict recommended study hours based on difficulty and urgency
- **Productivity Scoring**: Calculate your productivity score based on your study history
- **Study Summary**: View a comprehensive summary of all your study records
- **Interactive Command-Line Interface**: Simple menu-driven interface for easy navigation

## Requirements

- Python 3.14 or higher
- scikit-learn >= 1.8.0

## Installation

1. Clone the repository:

```bash
git clone https://github.com/rohan-prasen/ai-study-planner.git
cd ai-study-planner
```

2. Install dependencies using `uv` (recommended):

```bash
uv sync
```

Alternatively, install using pip:

```bash
pip install scikit-learn>=1.8.0
```

## Usage

Run the application:

```bash
uv run main.py
```

Alternatively, if you prefer using Python directly:

```bash
python main.py
```

### Menu Options

The application provides the following options:

1. **Add Record**: Add a new study session record

   - Enter subject name
   - Enter difficulty level (1-10)
   - Enter urgency in days left
   - Enter actual study hours spent

2. **Train**: Train the machine learning model with your study data

   - Must be done before making predictions
   - Uses all recorded data points to build the prediction model

3. **Predict**: Get AI-recommended study hours

   - Enter difficulty level (1-10)
   - Enter urgency in days left
   - Receive predicted study hours based on the trained model

4. **Score**: View your productivity score

   - Calculated based on average study hours
   - Score ranges from 0-100

5. **Summary**: Display all study records

   - Shows subject, difficulty, days left, and hours for each record

6. **Exit**: Close the application

## How It Works

The AI Study Planner uses a linear regression model to predict study hours based on two key factors:

- **Difficulty**: A scale from 1-10 indicating how challenging the subject is
- **Urgency**: The number of days remaining until the deadline or exam

The model starts with seed data and learns from each study record you add. As you input more data, the predictions become more accurate and personalized to your study patterns.

### Example Workflow

1. Add several study records with different difficulty and urgency levels
2. Train the model to learn from your data
3. Use predictions to plan future study sessions
4. Track your productivity score over time
5. Review your study summary to identify patterns

## Project Structure

```
ai-study-planner/
├── main.py           # Main application code
├── pyproject.toml    # Project configuration and dependencies
├── README.md         # Project documentation
└── uv.lock          # Dependency lock file
```

## Contributing

Contributions are welcome! If you'd like to contribute to this project:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Author

**rohan-prasen**

- GitHub: [@rohan-prasen](https://github.com/rohan-prasen)

## Acknowledgments

Built with [scikit-learn](https://scikit-learn.org/) for machine learning capabilities.
