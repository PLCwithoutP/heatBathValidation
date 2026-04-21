import argparse
import pandas as pd
import matplotlib.pyplot as plt
import sys

def main():
    parser = argparse.ArgumentParser(description="Automated CFD Relaxation Plotter")
    parser.add_argument("--case", nargs=2, action='append', metavar=('LABELS', 'FILE'),
                        help="Add a case: provide labels (comma-separated) and file path")
    parser.add_argument("--field", type=str, required=True, help="Y-axis label")
    parser.add_argument("--title", type=str, default="Temperature Relaxation", help="Plot title")
    parser.add_argument("--output", type=str, default="relaxation_plot.png", help="Output filename")

    args = parser.parse_args()
    if not args.case:
        print("Error: Provide at least one case using --case 'Label' 'path.csv'")
        sys.exit(1)

    # --- Publication Quality Styling ---
    plt.rcParams.update({
        "font.size": 11,
        "axes.grid": True,
        "grid.alpha": 0.4,
        "legend.fontsize": 10,
        "legend.frameon": True,
        "legend.edgecolor": "black"
    })

    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Specified "live colors" cycle
    colors = ['purple', 'navy', 'red', 'orange', 'lime', 'darkgreen', 'blue', 'darkred']
    
    # Marker pool: + x - o . & (Note: '-' mapped to '_', '&' mapped to '*')
    markers_pool = ['+', 'x', '_', 'o', '.', '*']
    
    plot_count = 0
    marker_ptr = 0

    for file_idx, (labels_str, file_path) in enumerate(args.case):
        try:
            df = pd.read_csv(file_path)
            df = df.sort_values(by=df.columns[0])
            
            time = df.iloc[:, 0]
            data_cols = df.iloc[:, 1:]
            user_labels = [l.strip() for l in labels_str.split(',')]
            
            # Pattern: 2 Line files, then 2 Marker files, then 2 Line files...
            is_marker_group = (file_idx // 2) % 2 == 1
            
            for i in range(data_cols.shape[1]):
                label = user_labels[i] if i < len(user_labels) else f"Col {i+1}"
                y_data = data_cols.iloc[:, i]
                current_color = colors[plot_count % len(colors)]
                
                style_kwargs = {
                    'label': label,
                    'color': current_color,
                    'alpha': 0.9,
                    'linewidth': 2
                }

                # Apply marker if in marker group and markers are still available
                if is_marker_group and marker_ptr < len(markers_pool):
                    style_kwargs.update({
                        'marker': markers_pool[marker_ptr],
                        'markersize': 8,
                        'linestyle': 'None'
                    })
                    marker_ptr += 1
                else:
                    style_kwargs.update({'linestyle': '-', 'linewidth': 2})

                ax.plot(time, y_data, **style_kwargs)
                plot_count += 1

        except Exception as e:
            print(f"Error processing {file_path}: {e}")

    # --- Plot Formatting ---
    ax.set_xscale('log')
    ax.set_xlabel('Time (s)', fontweight='bold')
    ax.set_ylabel(args.field, fontweight='bold')
    ax.set_title(args.title, fontsize=14, pad=15)
    ax.grid(True, which="major", color='gray', linestyle='-', alpha=0.5)
    ax.grid(True, which="minor", color='lightgray', linestyle=':', alpha=0.3)
    ax.legend(loc='best')
    plt.tight_layout()
    
    plt.savefig(args.output, dpi=400)
    print(f"\nSaved publication-quality plot to: {args.output}")

if __name__ == "__main__":
    main()
