import pandas as pd
import os

# Load original survey dataset
df = pd.read_csv(r'C:\Study\Data Analytics and Visualization Capstone Project\Data\survey_data_updated 5.csv')

# Shorten age names
age_names = {
    'Under 18 years old': 'Under 18',
    '18-24 years old': '18-24',
    '25-34 years old': '25-34',
    '35-44 years old': '35-44',
    '45-54 years old': '45-54',
    '55-64 years old': '55-64',
    '65 years or older': '65+',
    'Prefer not to say': 'Prefer not to say'
}

df['Age'] = df['Age'].replace(age_names)

# Another manual replacement dictionary
country_names = {
    'Republic of Korea': 'South Korea',
    'United States of America': 'United States',
    'United Kingdom of Great Britain and Northern Ireland': 'United Kingdom'
}

df['Country'] = df['Country'].replace(country_names)

# A third manual replacement dictionary
ed_names = {
    'Bachelor\'s degree (B.A., B.S., B.Eng., etc.)': 'Bachelor\'s degree',
    'Master\'s degree (M.A., M.S., M.Eng., MBA, etc.)': 'Master\'s degree',
    'Some college/university study without earning a degree': 'Unfinished degree',
    'Secondary school (e.g. American high school, German Realschule or Gymnasium, etc.)': 'Secondary school',
    'Professional degree (JD, MD, Ph.D, Ed.D, etc.)': 'Professional degree',
    'Associate degree (A.A., A.S., etc.)': 'Associate degree',
    'Something else': 'Other',
    'Primary/elementary school': 'Primary school'
}

df['EdLevel'] = df['EdLevel'].replace(ed_names)
# Standardized columns for Cognos
panel_columns = [
    'PanelID',
    'Category',
    'Breakdown',
    'Country',
    'Respondents'
]


# Function 1: Multi-select survey questions
def prepare_multiselect(df, column, panel_id, top_n=10):

    df_temp = df[['ResponseId', column]].copy()

    # Split multiple responses
    df_temp[column] = df_temp[column].fillna('').str.split(';')

    # Separate responses into individual rows
    df_temp = df_temp.explode(column)

    # Clean responses
    df_temp[column] = df_temp[column].str.strip()

    df_temp = df_temp[
        df_temp[column].notna() &
        (df_temp[column] != '')
    ]

    # Count unique respondents
    df_gb = (
        df_temp.groupby(column)['ResponseId']
        .nunique()
        .reset_index(name='Respondents')
    )

    # Capture top N responses
    df_gb = df_gb.nlargest(top_n, 'Respondents')

    # Standardize column names
    df_panel = pd.DataFrame({
        'PanelID': panel_id,
        'Category': df_gb[column].values,
        'Breakdown': '',
        'Country': '',
        'Respondents': df_gb['Respondents'].values
    })

    return df_panel


# DASHBOARD 1: CURRENT TECHNOLOGY USAGE
df_d1_p1 = prepare_multiselect(
    df, 'LanguageHaveWorkedWith', 'D1_P1'
)
df_d1_p2 = prepare_multiselect(
    df, 'DatabaseHaveWorkedWith', 'D1_P2'
)
df_d1_p3 = prepare_multiselect(
    df, 'PlatformHaveWorkedWith', 'D1_P3'
)
df_d1_p4 = prepare_multiselect(
    df, 'WebframeHaveWorkedWith', 'D1_P4'
)

# DASHBOARD 2: FUTURE TECHNOLOGY PREFERENCES

df_d2_p1 = prepare_multiselect(
    df, 'LanguageWantToWorkWith', 'D2_P1'
)

df_d2_p2 = prepare_multiselect(
    df, 'DatabaseWantToWorkWith', 'D2_P2'
)

df_d2_p3 = prepare_multiselect(
    df, 'PlatformWantToWorkWith', 'D2_P3'
)

df_d2_p4 = prepare_multiselect(
    df, 'WebframeWantToWorkWith', 'D2_P4'
)


# Function 2: Single-response survey questions
def prepare_single(df, column, panel_id, is_country=False):

    df_temp = df[['ResponseId', column]].dropna().copy()

    df_temp[column] = df_temp[column].astype(str).str.strip()

    df_temp = df_temp[df_temp[column] != '']

    df_gb = (
        df_temp.groupby(column)['ResponseId']
        .nunique()
        .reset_index(name='Respondents')
    )

    df_panel = pd.DataFrame({
        'PanelID': panel_id,
        'Category': df_gb[column].values,
        'Breakdown': '',
        'Country': (
            df_gb[column].values if is_country else ''
        ),
        'Respondents': df_gb['Respondents'].values
    })

    return df_panel


df_d3_p1 = prepare_single(
    df, 'Age', 'D3_P1'
)

df_d3_p2 = prepare_single(
    df, 'Country', 'D3_P2',
    is_country=True
)

df_d3_p3 = prepare_single(
    df, 'EdLevel', 'D3_P3'
)


# Function 3: Two-dimensional survey questions
def prepare_two_dimensions(df, column1, column2, panel_id):

    df_temp = df[
        ['ResponseId', column1, column2]
    ].dropna().copy()

    df_gb = (
        df_temp.groupby([column1, column2])['ResponseId']
        .nunique()
        .reset_index(name='Respondents')
    )

    df_panel = pd.DataFrame({
        'PanelID': panel_id,
        'Category': df_gb[column1].values,
        'Breakdown': df_gb[column2].values,
        'Country': '',
        'Respondents': df_gb['Respondents'].values
    })

    return df_panel


df_d3_p4 = prepare_two_dimensions(
    df, 'Age', 'EdLevel', 'D3_P4'
)

# COMBINE ALL 12 PANELS

df_combined = pd.concat(
    [
        df_d1_p1,
        df_d1_p2,
        df_d1_p3,
        df_d1_p4,
        df_d2_p1,
        df_d2_p2,
        df_d2_p3,
        df_d2_p4,
        df_d3_p1,
        df_d3_p2,
        df_d3_p3,
        df_d3_p4
    ],
    ignore_index=True
)

# Export combined dataset
output_path = (
    r'C:\Study\Data Analytics and Visualization Capstone Project'
    r'\Data\Cleaned\cognos_combined_panels.csv'
)

df_combined.to_csv(output_path, index=False)
