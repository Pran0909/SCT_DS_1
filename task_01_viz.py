import pandas as pd           
import matplotlib.pyplot as plt 
import seaborn as sns           
sns.set_style("whitegrid")
df = pd.read_csv('train.csv')

print("first 5 rows:")
print(df.head())


plt.figure(figsize=(7, 5))
df['Sex'].value_counts().plot(
    kind='bar', 
    color=['skyblue', 'coral'], 
    edgecolor='black'
)

plt.title('Distribution of Passengers by Gender')
plt.xlabel('Gender')
plt.ylabel('Number of Passengers')
plt.xticks(rotation=0)
plt.show() 