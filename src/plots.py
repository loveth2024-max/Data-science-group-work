"""Plotting helpers: one style, one size and numbered file names for every figure."""
import os

import matplotlib.pyplot as plt
import seaborn as sns

FIGURE_SIZE = (8, 5)      # inches, the same for every figure
FIGURE_FOLDER = "figures"


def set_style():
    """Use the same style for every chart, with a colour-blind-safe palette."""
    sns.set_theme(style="ticks", palette="colorblind", color_codes=True, font_scale=0.8,
                  rc={"figure.figsize": FIGURE_SIZE})


def save_fig(number, name):
    """Save the current chart as figures/figure_01_name.png at one size, then show it."""
    os.makedirs(FIGURE_FOLDER, exist_ok=True)
    fig = plt.gcf()
    fig.set_size_inches(FIGURE_SIZE)
    fig.tight_layout()
    path = f"{FIGURE_FOLDER}/figure_{number:02d}_{name}.png"
    fig.savefig(path, dpi=300)
    plt.show()
    print("Saved", path)
