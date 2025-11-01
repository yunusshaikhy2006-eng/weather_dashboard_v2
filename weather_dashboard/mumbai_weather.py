import requests
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Fetch real-time weather data for Mumbai
url = "https://api.open-meteo.com/v1/forecast?latitude=19.07&longitude=72.88&hourly=temperature_2m,relative_humidity_2m,windspeed_10m"
response = requests.get(url)
data = response.json()

# Step 2: Extract temperature, humidity, and windspeed
hours = list(range(len(data["hourly"]["temperature_2m"])))
temps = data["hourly"]["temperature_2m"]
humidity = data["hourly"]["relative_humidity_2m"]
windspeed = data["hourly"]["windspeed_10m"]

# Step 3: Create a DataFrame
df = pd.DataFrame({
    "Hour": hours,
    "Temperature (°C)": temps,
    "Humidity (%)": humidity,
    "Wind Speed (km/h)": windspeed
})

# Step 4: Analyze the data
print("📊 Mumbai Weather Analysis:")
print("Average Temperature:", round(df["Temperature (°C)"].mean(), 2))
print("Average Humidity:", round(df["Humidity (%)"].mean(), 2))
print("Average Wind Speed:", round(df["Wind Speed (km/h)"].mean(), 2))

# Step 5: Plot the trends
plt.figure(figsize=(12, 6))
plt.plot(df["Hour"], df["Temperature (°C)"], label='Temperature (°C)', color='red')
plt.plot(df["Hour"], df["Humidity (%)"], label='Humidity (%)', color='blue')
plt.plot(df["Hour"], df["Wind Speed (km/h)"], label='Wind Speed (km/h)', color='green')

plt.title("Mumbai Weather Data (Hourly)")
plt.xlabel("Hour")
plt.ylabel("Values")
plt.legend()
plt.grid(True)
plt.show()

# Step 6: Save the data
df.to_csv("mumbai_weather_report.csv", index=False)
print("\n✅ Data saved to mumbai_weather_report.csv")
