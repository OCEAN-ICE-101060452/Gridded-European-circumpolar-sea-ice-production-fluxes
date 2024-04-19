# ChatGPT made this colormap from Fig 3.
from matplotlib.colors import LinearSegmentedColormap

# Define the colors with the appropriate format including the lower black region
cmap_data = {
    'red':   ((0.0, 0.0, 0.0),
              (0.2, 0.0, 0.0),
              (0.25, 0.0, 0.0),
              (0.5, 1.0, 1.0),
              (0.75, 1.0, 1.0),
              (1.0, 1.0, 1.0)),

    'green': ((0.0, 0.0, 0.0),
              (0.2, 0.0, 0.0),
              (0.25, 0.5, 0.5),
              (0.5, 1.0, 1.0),
              (0.75, 0.5, 0.5),
              (1.0, 0.0, 0.0)),

    'blue':  ((0.0, 0.0, 0.0),
              (0.2, 0.0, 0.0),
              (1.0, 0.0, 0.0))
}

# Create a color map
palette = LinearSegmentedColormap('custom_cmap', cmap_data)
palette.set_over("#ff0000")
palette.set_bad("#b0b0b0")
palette.set_under("#0000f0")
