# City Safety Analyzer - Simple Version
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('dataset.csv', parse_dates=['Date'])
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.to_period('M').astype(str)
df['Closed'] = (df['Status'].str.lower() == 'closed').astype(int)
df['Total'] = 1

monthly = df.groupby(['City','Month']).agg(Closed=('Closed','sum'), Total=('Total','sum')).reset_index()
monthly['Closure_Rate_%'] = (monthly['Closed'] / monthly['Total']) * 100
print("\n=== Monthly Closure Rate by City ===")
print(monthly[['City','Month','Closure_Rate_%']])

yearly = df.groupby(['City','Year']).agg(Closed=('Closed','sum'), Total=('Total','sum')).reset_index()
yearly['Closure_Rate_%'] = (yearly['Closed'] / yearly['Total']) * 100
print("\n=== Yearly Closure Rate by City ===")
print(yearly[['City','Year','Closure_Rate_%']])

alerts_monthly = monthly[monthly['Closure_Rate_%'] < 50]
alerts_yearly = yearly[yearly['Closure_Rate_%'] < 50]
if not alerts_monthly.empty:
    print("\n[ALERT] Low monthly closure rate (<50%):")
    print(alerts_monthly[['City','Month','Closure_Rate_%']])
if not alerts_yearly.empty:
    print("\n[ALERT] Low yearly closure rate (<50%):")
    print(alerts_yearly[['City','Year','Closure_Rate_%']])

monthly_avg = monthly.groupby('City')['Closure_Rate_%'].mean().reset_index().sort_values('Closure_Rate_%', ascending=False)
plt.figure(figsize=(8,5))
plt.bar(monthly_avg['City'], monthly_avg['Closure_Rate_%'])
plt.title('Average Monthly Closure Rate by City')
plt.ylabel('Closure Rate (%)')
plt.ylim(0,100)
plt.tight_layout()
plt.savefig('avg_monthly_closure_rate_by_city.png')

for yr in yearly['Year'].unique():
    sub = yearly[yearly['Year']==yr].sort_values('Closure_Rate_%', ascending=False)
    plt.figure(figsize=(8,5))
    plt.bar(sub['City'], sub['Closure_Rate_%'])
    plt.title(f'Yearly Closure Rate by City - {yr}')
    plt.ylabel('Closure Rate (%)')
    plt.ylim(0,100)
    plt.tight_layout()
    plt.savefig(f'yearly_closure_rate_by_city_{yr}.png')

print("\nSaved charts: avg_monthly_closure_rate_by_city.png and yearly_closure_rate_by_city_*.png")
