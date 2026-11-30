# Deep Learning-Based Estimation of Left Ventricular Ejection Fraction from Echocardiogram Videos

**M.Tech CSE (AI & ML) – Major Project Phase-I (MTCSAIML303P)**
Kalinga University, Atal Nagar (C.G.) · Session July 2026 – December 2026
**Author:** Aditi Priya (Roll No. 26125080)

## Overview
Ejection fraction (EF), the percentage of blood the left ventricle pumps out with every beat, is the key measure used to diagnose heart failure.
This project estimates EF directly from apical four-chamber echocardiogram videos using a three-stage deep learning pipeline:

1. **Lightweight U-Net** segments the left ventricle in every frame.
2. **Spatiotemporal encoder** (R(2+1)D / video transformer) learns cardiac motion.
3. **Regression head with Monte-Carlo dropout** outputs EF ± uncertainty, averaged beat-to-beat, with Grad-CAM explanations.

![Architecture](assets/architecture.png)

## Datasets
| Dataset | Use |
|---|---|
| [EchoNet-Dynamic](https://echonet.github.io/dynamic/) (10,030 A4C videos) | Training / validation / internal test |
| [CAMUS](https://www.creatis.insa-lyon.fr/Challenge/camus/) (500 patients) | External validation |

The datasets are **not** included in this repository. Download them under their research licences and place them in `data/`.

## Evaluation
MAE, RMSE, R² (EF regression) · Dice (segmentation) · AUC (EF < 50 %) · uncertainty–error correlation · parameters and inference time.
Target: match the published EchoNet-Dynamic benchmark (MAE ≈ 4.1 %) with a lighter, explainable model.

## Repository structure
```
docs/        Phase-I dissertation report (PDF + Word)
assets/      Figures used in the report
src/         Source code (implementation in Phase-II)
requirements.txt
```

## Status
- [x] Phase-I: literature review, problem identification, dataset study, architecture and evaluation design
- [ ] Phase-II: baseline reproduction, training, ablations, CAMUS validation, Streamlit demo

## Key references
- Ouyang et al., *Video-based AI for beat-to-beat assessment of cardiac function*, Nature, 2020.
- Leclerc et al., *Deep learning for segmentation using an open large-scale dataset in 2D echocardiography*, IEEE TMI, 2019.
- Tran et al., *A closer look at spatiotemporal convolutions for action recognition*, CVPR, 2018.
