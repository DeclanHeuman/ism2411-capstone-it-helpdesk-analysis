# ISM2411 Capstone: IT Help Desk Ticket Analysis

## Project Video

[Watch my 5-minute capstone presentation]https://www.youtube.com/watch?v=9zC39KFfF9I

## Project Overview

This project analyzes a fictional dataset of 5,000 IT help desk support tickets. The purpose of the analysis is to identify business trends involving support categories, ticket priorities, resolution times, revenue, and customer satisfaction.

The dataset was cleaned and analyzed using Python, Pandas, and Matplotlib. The final analysis contains 4,957 records.

## Business Questions

1. Which IT support categories generate the most revenue, and which receive the most tickets?
2. How does ticket priority affect resolution time and customer satisfaction?
3. Which communication channel provides the fastest resolutions and highest customer satisfaction?

## Data Cleaning

Before analyzing the dataset, I performed several cleaning steps:

- Standardized column names and text formatting.
- Corrected misspelled support categories.
- Converted billed amounts into numeric values.
- Removed 40 duplicate records.
- Removed 3 records containing impossible resolution times of 9,999 hours.
- Labeled missing support channels as "Unknown."
- Left missing satisfaction scores blank rather than estimating them.

The final cleaned dataset contained 4,957 records.

## Key Findings

### 1. Support Category Performance

My code generated the highest total billed amount at $613,818.78. Password Reset received the most tickets, with 921 tickets.

### 2. Ticket Priority

Critical tickets took an average of 21.7 hours to resolve and had an average satisfaction score of 3.72 out of 5. Low-priority tickets averaged 6.1 hours and had a satisfaction score of 4.43.

### 3. Support Channels

Chat had the fastest average resolution time at 7.8 hours and the highest average satisfaction score at 4.50 out of 5. Portal had the longest average resolution time at 12.1 hours.

## Tools Used

- Python
- Pandas
- Matplotlib
- GitHub
- Visual Studio Code

## Project Structure

- `capstone_declan.py` — Main Python analysis script.
- `data/capstone_it_helpdesk.csv` — Original dataset.
- `data/clean_data.csv` — Cleaned dataset.
- `charts/` — Generated visualizations.
- `capstone_report.pdf` — Final written report.
- `README.md` — Project documentation.

## How to Run the Project

1. Download or clone this repository.

2. Install the required libraries:

   ```bash
   python3 -m pip install pandas matplotlib
   ```

3. Run the Python script from the main project folder:

   ```bash
   python3 capstone_declan.py
   ```

The script will analyze the original dataset, generate the charts, and create the cleaned dataset.

## Conclusion

This analysis identified opportunities to improve IT support operations. Management could focus on specialized support for high-revenue categories, improve the handling of critical tickets, and investigate why Chat support performs better than other communication channels.

These findings describe relationships in the dataset and do not necessarily prove that one factor causes another.

## AI Disclosure

AI assistance was used to help organize and draft portions of the code and report. All numerical results were calculated directly from the dataset.
