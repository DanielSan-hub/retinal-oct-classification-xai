# Retinal OCT Classification and Explainability

Bachelor thesis work by Daniele Ippolito on deep learning for retinal OCT disease/anomaly classification, with a focus on controlled evaluation, calibration, and explainability.

The public snapshot contains the final thesis PDF and a sanitized Colab notebook. Raw OCT images, patient-level filenames, model checkpoints, Drive paths, and private dataset files are not redistributed.

## Artifacts

- [`notebooks/retinal_oct_classification_xai_colab.ipynb`](notebooks/retinal_oct_classification_xai_colab.ipynb): final Colab notebook with outputs stripped for publication.
- [`thesis/Daniele_Ippolito_Tesi_Finale.pdf`](thesis/Daniele_Ippolito_Tesi_Finale.pdf): final thesis PDF.
- [`docs/DATA_STATEMENT.md`](docs/DATA_STATEMENT.md): data availability and privacy notes.
- [`docs/MODEL_CARD.md`](docs/MODEL_CARD.md): model card and limitations.
- [`docs/ATTRIBUTION.md`](docs/ATTRIBUTION.md): external model, paper, and library attribution.

## Research question

Can modern deep-learning backbones classify retinal OCT images across `healthy`, `early_disease`, and `severe_disease` classes while producing usable evidence for inspection through calibration metrics, saliency maps, and segmentation-assisted explainability?

## Methods

The thesis compares three backbones under a shared PyTorch pipeline:

- RETFound MAE OCT as a retinal-domain foundation model.
- DINOv2 ViT-B/14 as a general-purpose self-supervised vision transformer.
- EfficientNet-B0 as a compact convolutional baseline.

The pipeline includes conservative OCT preprocessing, class-aware evaluation, K-fold or hold-out validation depending on patient grouping availability, calibration metrics, Grad-CAM++/EigenCAM, Attention Rollout for transformer models, and MedSAM-assisted segmentation prompts.

## Verified thesis results

Metrics below are taken from the final thesis PDF, Table 4.1 / Chapter 4. Lower is better for ECE and Brier Score.

| Model | Macro-F1 | Balanced accuracy | AUC macro | AP macro | ECE | Brier score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EfficientNet-B0 | 0.831 | 0.832 | 0.924 | 0.850 | 0.158 | 0.323 |
| DINOv2 ViT-B/14 | 0.430 | 0.444 | 0.567 | 0.424 | 0.155 | 0.690 |
| RETFound MAE OCT | 0.841 | 0.841 | 0.940 | 0.891 | 0.084 | 0.264 |

RETFound is the strongest model in this snapshot, combining the best classification metrics with the best calibration.

## Reproduction notes

This is a publication snapshot, not a packaged clinical system.

1. Open the notebook in Google Colab with a GPU runtime.
2. Install the environment from `requirements.txt` or run the notebook setup cell.
3. Provide an authorized OCT dataset locally in Colab. The expected class folders are:
   - `healthy`
   - `early_disease`
   - `severe_disease`
4. Build `train.csv` from the class folders using the notebook utility.
5. Run preprocessing, fold creation, training, evaluation, and explainability cells.

The notebook is intentionally not executable from this repository alone because the raw data and checkpoints are not redistributed.

## Publication integrity check

Run:

```bash
python scripts/validate_public_snapshot.py
```

The check verifies that the public notebook has no outputs, that known private-data markers and common secret formats are absent, that large model/dataset files are not present, and that the thesis PDF hash matches the reviewed artifact.

## License status

No license is added yet. The thesis code, medical-data constraints, and third-party model/data dependencies should be reviewed before selecting a redistribution license.
