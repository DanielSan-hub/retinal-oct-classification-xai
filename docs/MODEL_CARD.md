# Model card

## Project

Retinal OCT classification and explainability pipeline to assist opthamologist in their work:

> Deep Learning per la classificazione di patologie e anomalie in immagini OCT retiniche

## Intended use

Research and portfolio demonstration only. This project is not a medical device and must not be used for clinical decision-making.

## Task

Three-class retinal OCT classification:

- `healthy`
- `early_disease`
- `severe_disease`

## Compared backbones

- RETFound MAE OCT
- DINOv2 ViT-B/14
- EfficientNet-B0

## Evaluation

The final thesis reports aggregate out-of-fold metrics for classification and calibration:

| Model | Macro-F1 | Balanced accuracy | AUC macro | AP macro | ECE | Brier score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EfficientNet-B0 | 0.831 | 0.832 | 0.924 | 0.850 | 0.158 | 0.323 |
| DINOv2 ViT-B/14 | 0.430 | 0.444 | 0.567 | 0.424 | 0.155 | 0.690 |
| RETFound MAE OCT | 0.841 | 0.841 | 0.940 | 0.891 | 0.084 | 0.264 |

## Explainability

The notebook includes:

- Grad-CAM++ and EigenCAM
- transformer attention rollout
- MedSAM-assisted segmentation from visual prompts
- evidence JSON and optional VLM-oriented interpretation utilities

## Limitations

- The raw dataset is not public in this repository.
- Results depend on dataset composition, scan devices, preprocessing, and patient grouping.
- The public notebook is a cleaned research snapshot, not a turn-key package.
- VLM sections are optional and may require additional model access and GPU memory.
- External foundation models and checkpoints have their own licenses and usage constraints.

## Safety note

No trained model weights are provided. Any downstream use requires independent validation, privacy review, and clinical oversight.
