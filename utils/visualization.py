from pathlib import Path
import matplotlib.pyplot as plt


def save_fig(filename, output_dir, dpi=150, fig=None):
    """
        Save a Matplotlib figure to the specified output directory.

        Parameters
        ----------
        filename : str
            Output filename, including its extension.
        output_dir : str or Path
            Directory where the figure will be saved.
        dpi : int, default=150
            Figure resolution.
        fig : matplotlib.figure.Figure, optional
            Figure to save. Defaults to the current figure.

        Returns
        -------
        Path
            Path to the saved figure.
    """

    # Create the output directory if it does not exist
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Build the output file path
    file_path = output_dir / filename

    # Retrieve the current figure if none is provided
    if fig is None:
        fig = plt.gcf()

    # Save the figure
    fig.savefig(
        file_path,
        dpi=dpi,
        bbox_inches="tight"
    )

    print(f"Figure saved to: {file_path}")

    return file_path