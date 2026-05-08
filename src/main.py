# imports
import argparse
import os
import pandas as pd
import matplotlib.pyplot as plt
from load_data import load_data
from face_detection import count_faces

# main
def main():
    # argparse
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--data",
        type=str,
        required=True,
        choices=["GDL", "IMP", "JDG"],
        help="Choose newspaper to process")

    parser.add_argument(
        "--sample_size",
        type=int,
        default=None,
        help="Number of images to process")

    args = parser.parse_args()

    # paths
    DATA_DIR = os.path.join("in", args.data)
    OUTPUT_DIR = "out"
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    csv_path = os.path.join(OUTPUT_DIR, f"{args.data}_results.csv")
    plot_path = os.path.join(OUTPUT_DIR, f"{args.data}_plot.png")

    # load data
    data = load_data(DATA_DIR)

    # run analysis
    results = []

    for i, item in enumerate(data):
        if i % 50 == 0:
            print(f"[{args.data}] {i}/{len(data)} processed")

        path = item["path"]
        decade = item["decade"]

        n_faces = count_faces(path)

        results.append({
            "decade": decade,
            "faces": n_faces,
            "has_face": 1 if n_faces > 0 else 0})

    # dataframe
    df = pd.DataFrame(results)

    # aggregate
    summary = df.groupby("decade").agg({
        "faces": "sum",
        "has_face": "mean"}).reset_index()

    # save csv
    summary.to_csv(csv_path, index=False)

    # plot
    plt.figure()
    plt.plot(summary["decade"], summary["has_face"]*100)
    plt.xlabel("Decade")
    plt.ylabel("Percentage of pages with faces")
    plt.title(f"{args.data}: Faces over time")
    plt.savefig(plot_path)
    plt.close()


if __name__ == "__main__":
    main()