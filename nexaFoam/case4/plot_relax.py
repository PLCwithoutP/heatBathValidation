import argparse
import pandas as pd
import matplotlib.pyplot as plt
import sys

def main():
    parser = argparse.ArgumentParser(description="Interactive CFD Relaxation Plotter")
    parser.add_argument("--case", nargs=2, action='append', metavar=('LABELS', 'FILE'),
                        help="Add a case: provide labels (comma-separated for multi-col) and file path")
    parser.add_argument("--field", type=str, required=True, help="Y-axis label (e.g. Temperature (K))")
    parser.add_argument("--title", type=str, default="Temperature Relaxation", help="Plot title")
    parser.add_argument("--output", type=str, default="relaxation_plot.png", help="Output filename")

    args = parser.parse_args()
    if not args.case:
        print("Error: Provide at least one case using --case 'Label' 'path.csv'")
        sys.exit(1)

    # --- Publication Quality Styling ---
    # Default font family is maintained as requested
    plt.rcParams.update({
        "font.size": 11,
        "axes.grid": True,
        "grid.alpha": 0.4,
        "legend.fontsize": 10,
        "legend.frameon": True,
        "legend.edgecolor": "black"
    })

    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Custom color cycle
    colors = ['blue', 'green', 'gold', 'purple', 'red']
    plot_count = 0

    for labels_str, file_path in args.case:
        try:
            # Load and sort by time (1st column)
            df = pd.read_csv(file_path)
            df = df.sort_values(by=df.columns[0])
            
            time = df.iloc[:, 0]
            data_cols = df.iloc[:, 1:]
            
            # Split labels for multi-column files
            user_labels = [l.strip() for l in labels_str.split(',')]
            
            for i in range(data_cols.shape[1]):
                label = user_labels[i] if i < len(user_labels) else f"Col {i+1}"
                y_data = data_cols.iloc[:, i]
                
                print(f"\n--- Dataset: {label} ---")
                choice = input("Plot as [l]ine, [m]arker, or [b]oth? ").lower().strip()
                
                # Fetch color based on plot count
                current_color = colors[plot_count % len(colors)]
                
                style_kwargs = {
                    'label': label,
                    'color': current_color,
                    'alpha': 0.9
                }

                if choice in ['m', 'b']:
                    # Ask user for specific marker preference
                    m_choice = input("Marker type: [+] or [x]? ").strip()
                    marker_type = '+' if m_choice == '+' else 'x'
                    style_kwargs.update({
                        'marker': marker_type, 
                        'markersize': 7,
                        'markeredgecolor': 'black', # Forces marker edges to be black
                        'markerfacecolor': 'black'  # Forces marker fill to be black
                    })
                    
                    if choice == 'm':
                        style_kwargs.update({'linestyle': 'None'})
                    else:
                        # Smooth line when both are selected
                        style_kwargs.update({'linestyle': '-', 'linewidth': 1.5})
                else:
                    # Default to smooth line for line-only plots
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
    
    # Logarithmic grid handling
    ax.grid(True, which="major", color='gray', linestyle='-', alpha=0.5)
    ax.grid(True, which="minor", color='lightgray', linestyle=':', alpha=0.3)
    
    ax.legend(loc='best')
    plt.tight_layout()
    
    plt.savefig(args.output, dpi=400)
    print(f"\nSaved publication-quality plot to: {args.output}")

if __name__ == "__main__":
    main()
