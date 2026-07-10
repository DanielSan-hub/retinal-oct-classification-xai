# Data statement

This repository does not redistribute the raw retinal OCT dataset.

The thesis describes a three-class OCT classification task:

- `healthy`
- `early_disease`
- `severe_disease`

The public notebook preserves the implementation and reproduction pathway, but all raw images, patient-level filenames, Drive folders, generated CSV manifests, trained checkpoints, and local runtime outputs are excluded.

## Privacy handling

Before publication:

- notebook outputs were stripped
- transient widget metadata was removed
- local Windows and Google Drive paths were scanned
- common API key and token formats were scanned
- raw OCT image folders and large dataset archives were excluded
- the final PDF text and figure pages were inspected for direct patient identifiers

The thesis PDF itself states that the example OCT images were anonymized by cropping the metadata band.

## Reproduction data

To reproduce the experiments, use only data you are authorized to process and redistribute according to the relevant clinical, institutional, and dataset-license constraints.

Expected local Colab layout:

```text
/content/data/
  healthy/
  early_disease/
  severe_disease/
```

The notebook can then generate a `train.csv` manifest from that structure.
