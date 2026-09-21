import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv(r'C:\Study\Data Analytics and Visualization Capstone Project\Data\survey_data_updated.csv')

df_1 = df[['EdLevel', 'ResponseId', 'ConvertedCompYearly']].copy()
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
#print(df_1['EdLevel'].value_counts())
ed_names = {'Bachelor’s degree (B.A., B.S., B.Eng., etc.)': 'Bachelor’s degree',
            'Master’s degree (M.A., M.S., M.Eng., MBA, etc.)': 'Master’s degree',
            'Some college/university study without earning a degree': 'Unfinished degree',
            'Secondary school (e.g. American high school, German Realschule or Gymnasium, etc.)': 'Secondary school',
            'Professional degree (JD, MD, Ph.D, Ed.D, etc.)': 'Professional degree',
            'Associate degree (A.A., A.S., etc.)': 'Associate degree',
            'Something else': 'Other',
            'Primary/elementary school': 'Primary school'}
df_1['EdLevel'] = df_1['EdLevel'].replace(ed_names)
q1_compy = df_1['ConvertedCompYearly'].describe()['25%']
q3_compy = df_1['ConvertedCompYearly'].describe()['75%']
iqr_compy = q3_compy - q1_compy
Lbound_compy = q1_compy - 1.5 * iqr_compy
Ubound_compy = q3_compy + 1.5 * iqr_compy
df_1['Compy'] = (df_1['ConvertedCompYearly'].where((df_1['ConvertedCompYearly'] >= Lbound_compy)
                                                   & (df_1['ConvertedCompYearly'] <= Ubound_compy)))
df_1 = df_1.dropna(subset=['EdLevel', 'Compy']).copy()
#mpl prototype
df_ed = df_1.groupby('EdLevel').agg(Respondents=('ResponseId', 'nunique'),
                                        MedianCompy=('Compy', 'median')).reset_index()
df_ed = df_ed.sort_values('Respondents', ascending=False)
#figure and first axis for ed count
fig, ax1 = plt.subplots(figsize=(12, 7))
bars = ax1.bar(
    df_ed['EdLevel'],
    df_ed['Respondents']
)
ax1.set_xlabel('Education Level')
ax1.set_ylabel('Number of Respondents')
ax1.tick_params(axis='x', rotation=45)
#second axis for compy
ax2 = ax1.twinx()
ax2.plot(
    df_ed['EdLevel'],
    df_ed['MedianCompy'],
    marker='o',
    linewidth=2,
    color='black'
)
ax2.set_ylabel('Median Annual Compensation')
plt.title('Respondent Distribution and Median Compensation by Education Level')
plt.tight_layout()
plt.show()
#save the dataset
df_1.to_csv(r'C:\Study\Data Analytics and Visualization Capstone Project\Data\Cleaned\panel_11.csv', index=False)
