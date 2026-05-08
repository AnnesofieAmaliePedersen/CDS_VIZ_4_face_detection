# Detecting faces in historical newspapers
This project implements a pretrained convolutional neural network (CNN), specifically the MTCNN face detection model to detect faces and analyse how frequently faces appear in newspapers across different decades. The objective is to explore whether the prevalence of images containing human faces increases over time in print media and to identify potential differences between newspapers.

## Data
The dataset consists of digitised newspaper pages from three historical Swiss newspapers: Journal de Genève (JDG), Gazette de Lausanne (GDL), and Impartial (IMP). Each image file contains metadata in its filename, including the newspaper name and publication date (year-month-day), which is used to group results by decade. The dataset can be downloaded from https://zenodo.org/records/3706863. The GDL images should be placed in following directory: `in/GDL`, the IMP images should be placed in: `in/IMP` and the JDG images should be placed in: `in/JDG`.

## Repo structure
```
Assignment4/
|
├── in/
|   ├── GDL                     # input GDL data
|   ├── IMP                     # input IMP data
|   └── JDG                     # input JDG data
|                           
├── out/
|   ├── GDL_results.csv         # results from GDL data
|   ├── GDL_plot.png            # GDL data results plot
|   ├── IMP_results.csv         # results from IMP data
|   ├── IMP_plot.png            # IMP data results plot
|   ├── JDG_results.csv         # results from JDG data
|   └── GDL_plot.png            # JDG data results plot
|
├── src/
|   ├── face_detection.py       # MTCNN face detection
|   ├── load_data.py            # data loading utilities
|   └── main.py                 # main pipeline
|
├── README.md       
├── requirements.txt            # python dependencies
└── setup.sh                    # environment setup
```

## Rerunning the analysis
### 1. Set up the virtual environment and install dependencies
Run the included setup.sh script:
```
bash setup.sh
```
This will create a virtual environment and install the required packages through following steps:
```
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
deactivate
```
### 2. Activate the environment
After setup, the environment must be activated before running the scripts to ensure the correct Python packages are used:
```
source venv/bin/activate
```
### 3. Run the scripts
The project is executed through a single main script:
```
python src/main.py –data <newspaper>
```
#### Required command line arguments
The `--data` argument specifies which newspaper to process: `GDL` (Gazette de Lausanne), `IMP` (Impartial) or `JDG` (Journal de Genéve)

#### Optional command line arguments
The script accepts a `--sample_size` argument, where the user specifies the number of images to process. This allows the analysis to be run on a subset of the data for faster testing. If the argument is not specified, all images are processed.

### 4. Deactivate environment
When finished rerunning the analysis, deactivate the environment:
```
deactivate
```

## Summary of results
The results and plots are available as csv and png files in `in/GDL_plot.png`, `in/GDL_results.csv`, `in/IMP_plot.png`, `in/IMP_results.csv`, `in/JDG_plot.png` and `in/JDG_results.csv`.

### GDL
The results show a clear increase in the proportion of pages containing faces over time. In the early decades 1790-1900 almost no faces are detected. There are only a few isolated occurrences. From around 1910s faces begin to appear more consistently, and the proportion gradually increases throughout the mid-20th century. 

The plot shows the noticeable upward trend with the percentage of pages containing faces increasing continuously, reaching approximately 32% in the 1990s.  

### IMP
The results show a strong and consistent increase in the presence of faces over time. Unlike GDL, faces are already present from the late 19th century with around 5-10% of pages containing faces.

The plot shows the consistent increase from the beginning and onwards, with particularly strong growth from the 1940s and again from around 1990s. The percentage reaches nearly 70% in the beginning of the 21st century.

### JDG
The results show a later onset of the presence of faces. In contrast to IMP, no faces are detected in the earlier decades but only begin to appear around the early 20th century. From this point the proportion of pages containing faces increases gradually, though with some fluctuations in the mid-20th century.

The plot shows that the growth becomes more pronounced from the 1940s and onwards, and the percentage continues to increase towards the end of the century, reaching approximately 24% in the 1990s.

## Limitations and possible improvements
There are several limitations to this approach that may affect the reliability of the results, and the results should therefore be interpreted as indicative trends rather than exact measurements. The first limitation is the use of a pretrained MTCNN model that is not specifically trained on historical newspaper images. In addition, the quality of the images varies significantly, and older scans are often noisy, low-resolution or contain distortions. Together, this increases the probability of under-detection, particularly in the earlier decades. Furthermore, while resizing the images in preprocessing improves runtime, it may also remove details and make smaller or less distinct faces harder to detect. This introduces a trade-off between accuracy and efficiency. Another limitation is that corrupted images are handled by skipping them during processing. While this ensures that the pipeline runs without interruption, it may introduce bias if such images are unevenly distributed across decades. Several improvements could be made to address these limitations. Fine-tuning the model on a dataset of historical images could make it more robust to the specific characteristics of newspaper scans. Additionally, more advanced preprocessing techniques, such as contrast enhancement or denoising, could improve detection performance by making facial features more distinguishable. Combining face detection with other forms of visual analysis, such as object detection, could also provide a more comprehensive understanding of the visual content. Finally, increasing computational resources or using more efficient processing strategies would allow for higher-resolution inputs without excessive runtime.