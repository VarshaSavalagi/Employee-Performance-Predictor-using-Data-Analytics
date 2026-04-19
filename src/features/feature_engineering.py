from sklearn.preprocessing import LabelEncoder

def feature_engineering(df):
    le = LabelEncoder()

    df['department'] = le.fit_transform(df['department'])
    df['performance'] = le.fit_transform(df['performance'])

    return df