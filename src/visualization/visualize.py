import matplotlib
matplotlib.use('Agg')  #  FIX: forces proper image rendering

import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_distribution(df):
    os.makedirs("outputs/plots", exist_ok=True)

    file_path = "outputs/plots/performance_distribution.png"

    plt.figure(figsize=(6,4))
    sns.countplot(x='performance', data=df)
    plt.title("Performance Distribution")

    plt.savefig(file_path, dpi=300, bbox_inches='tight')  #  HIGH QUALITY
    plt.close()

    print(f" Saved: {file_path}")


def plot_correlation(df):
    os.makedirs("outputs/plots", exist_ok=True)

    file_path = "outputs/plots/correlation_matrix.png"

    plt.figure(figsize=(8,6))
    sns.heatmap(df.corr(), annot=True, cmap="coolwarm")

    plt.title("Correlation Matrix")

    plt.savefig(file_path, dpi=300, bbox_inches='tight')
    plt.close()

    print(f" Saved: {file_path}")