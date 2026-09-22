import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r'C:\Study\Data Analytics and Visualization Capstone Project\Data\survey_data_updated.csv')
df_1 = df[['ResponseId', 'EdLevel', 'Age']].copy()
ed_names = {'Bachelor’s degree (B.A., B.S., B.Eng., etc.)': 'Bachelor’s degree',
            'Master’s degree (M.A., M.S., M.Eng., MBA, etc.)': 'Master’s degree',
            'Some college/university study without earning a degree': 'Unfinished degree',
            'Secondary school (e.g. American high school, German Realschule or Gymnasium, etc.)': 'Secondary school',
            'Professional degree (JD, MD, Ph.D, Ed.D, etc.)': 'Professional degree',
            'Associate degree (A.A., A.S., etc.)': 'Associate degree',
            'Something else': 'Other',
            'Primary/elementary school': 'Primary school'}
df_1['EdLevel'] = df_1['EdLevel'].replace(ed_names)
df_1 = df_1.dropna(subset=['EdLevel', 'Age'])
df_1 = df_1[(df_1['EdLevel'] != '') & (df_1['Age'] != '')]
#mpl preview
df_gb = df_1.groupby(['EdLevel', 'Age'])['ResponseId'].nunique().reset_index(name='Respondents')
df_pv = df_gb.pivot(index='Age', columns='EdLevel', values='Respondents').fillna(0)
df_pv.plot(kind='bar', stacked=True, figsize=(12, 7))
plt.title('Respondents by Age and Education Level')
plt.xlabel('Age')
plt.ylabel('Number of Respondents')
plt.xticks(rotation=45)
plt.legend(title='Education Level', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
#save the dataset
df_1.to_csv(r'C:\Study\Data Analytics and Visualization Capstone Project\Data\Cleaned\panel_12.csv', index=False)
