import pandas as pd
import matplotlib.pyplot as plt
path = 'C:\Study\Data Analytics and Visualization Capstone Project\Data\Prep\job-postings.xlsx'
df = pd.read_excel(path)
df = df.sort_values(by='Jobs', ascending=False)
# create a bar chart from the job postings Excel file we scraped and save it as a png file
df.plot(
    x="Location",
    y="Jobs",
    kind="bar",
    color="skyblue",
    edgecolor="black",
    linewidth=1.5,
    legend=False
)
plt.title("Job postings by Location")
plt.xlabel("Location")
plt.ylabel("Number of Jobs")
plt.savefig(
    r'C:\Study\Data Analytics and Visualization Capstone Project\Data\Prep\job-postings-chart.png',
    dpi=300,
    bbox_inches='tight'
)
plt.show()
