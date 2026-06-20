from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
from datetime import datetime


driver = webdriver.Chrome()

try:
    
    driver.get("https://coinmarketcap.com/")

    
    WebDriverWait(driver, 20).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "tbody tr"))
    )

    
    rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")

    coin_names = []
    symbols = []
    prices = []
    timestamps = []

    
    for row in rows[:10]:
        try:
            data = row.text.split("\n")

            if len(data) < 3:
                continue

            coin_name = data[1]
            symbol = data[2]

            price = "N/A"
            for item in data:
                if item.startswith("$"):
                    price = item
                    break

            coin_names.append(coin_name)
            symbols.append(symbol)
            prices.append(price)
            timestamps.append(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        except Exception as e:
            print("Skipping row:", e)


    df = pd.DataFrame({
        "Coin Name": coin_names,
        "Symbol": symbols,
        "Price": prices,
        "Timestamp": timestamps
    })

    print("\nTop 10 Cryptocurrencies\n")
    print(df)

    df.to_csv(r"C:\Users\MY\Downloads\crypto_data.csv", index=False)

    print("\nCSV file 'crypto_data.csv' created successfully!")

finally:
    input("\nPress Enter to close...")
    driver.quit()  