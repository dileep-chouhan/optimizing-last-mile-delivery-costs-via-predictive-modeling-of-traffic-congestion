import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
# --- 1. Synthetic Data Generation ---
# Generate synthetic data for delivery times and traffic conditions
np.random.seed(42)  # for reproducibility
num_deliveries = 500
data = {
    'Delivery_Time': np.random.randint(10, 60, num_deliveries), # Delivery time in minutes
    'Distance': np.random.uniform(1, 20, num_deliveries), # Distance in km
    'Time_of_Day': np.random.choice(['Morning', 'Afternoon', 'Evening'], num_deliveries),
    'Day_of_Week': np.random.choice(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], num_deliveries),
    'Traffic_Index': np.random.randint(1, 10, num_deliveries) # Higher value indicates more congestion
}
df = pd.DataFrame(data)
# --- 2. Data Preprocessing ---
# Convert categorical features to numerical using one-hot encoding
df = pd.get_dummies(df, columns=['Time_of_Day', 'Day_of_Week'], drop_first=True)
# --- 3. Predictive Modeling ---
# Build a linear regression model to predict delivery time based on traffic and other factors
X = df.drop('Delivery_Time', axis=1)
y = df['Delivery_Time']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)
# --- 4. Model Evaluation (optional, for demonstration)---
# Evaluate the model (this part is not strictly necessary for the core task)
r_sq = model.score(X_train, y_train)
print(f"Coefficient of determination (R^2): {r_sq}")
# --- 5. Visualization ---
# Visualize the relationship between traffic index and delivery time
plt.figure(figsize=(8, 6))
sns.regplot(x='Traffic_Index', y='Delivery_Time', data=df)
plt.title('Traffic Index vs. Delivery Time')
plt.xlabel('Traffic Index')
plt.ylabel('Delivery Time (minutes)')
plt.grid(True)
plt.tight_layout()
output_filename = 'traffic_delivery_time.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
# --- 6.  Proactive Congestion Avoidance (Conceptual Example) ---
#  In a real-world scenario, you would use the model to predict delivery times 
#  under different traffic conditions and optimize routes accordingly.  This 
#  section is a placeholder to illustrate the next steps.
# Example:  Assume a threshold traffic index above which we need to adjust routes.
traffic_threshold = 7
congestion_avoidance_suggestions = df[df['Traffic_Index'] > traffic_threshold]
print("\nDeliveries requiring congestion avoidance:")
print(congestion_avoidance_suggestions)
# Note:  The specific implementation of route optimization would require 
# integration with mapping APIs and route planning algorithms, beyond the scope
# of this simplified example.