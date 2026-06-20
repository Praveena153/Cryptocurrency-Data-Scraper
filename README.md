# Cryptocurrency Data Scraper

## Project Overview
This project is a web scraping application developed using Python, Selenium, and Pandas. It collects real-time cryptocurrency data from CoinMarketCap and stores it in a CSV file.

## Features
- Extracts top 10 cryptocurrencies
- Collects coin name, symbol, and current price
- Adds timestamp for tracking data collection time
- Stores data in CSV format
- Uses Selenium for browser automation

## Technologies Used
- Python
- Selenium
- Pandas
- Chrome WebDriver

## How It Works
1. Opens CoinMarketCap website.
2. Waits for the cryptocurrency table to load.
3. Extracts the top 10 cryptocurrency details.
4. Adds the current timestamp.
5. Creates a Pandas DataFrame.
6. Saves the data to a CSV file.

## Output
The generated CSV file contains:
- Coin Name
- Symbol
- Price
- Timestamp

## Learning Outcomes
- Web Scraping
- Browser Automation
- Data Extraction
- Data Handling with Pandas
- CSV File Management

## Future Enhancements
- Scrape Top 50 or Top 100 cryptocurrencies
- Store data in a database
- Generate charts and visualizations
- Create automated alerts for price changes

## Author
Praveena R
