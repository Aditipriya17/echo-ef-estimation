# Deep Learning-Based Estimation of Left Ventricular Ejection Fraction from Echocardiogram Videos

**M.Tech major project, Kalinga University** · Author: Aditi Priya

> **Status:** Phase I (literature review, dataset study and architecture) is complete. The code in `src/` is a skeleton; training starts in Phase II. No model has been trained and no results are reported yet.

> Research project only. Not for clinical use.

## Overview
Ejection fraction (EF), the percentage of blood the left ventricle pumps out with every beat, is the key measure used to diagnose heart failure.
This project aims to estimate EF directly from apical four-chamber echocardiogram videos using a three-stage deep learning pipeline:

1. **Lightweight U-Net** segments the left ventricle in every frame.
2. **Spatiotemporal encoder** (R(2+1)D / video transformer) learns cardiac motion.
3. **Regression head with Monte-Carlo dropout** outputs EF ± uncertainty, averaged beat-to-beat, with Grad-CAM explanations.

![Architecture](assets/architecture.png)

## Planned datasets
| Dataset | Use |
|---|---|
| [EchoNet-Dynamic](https://echonet.github.io/dynamic/) (10,030 A4C videos) | Training / validation / internal test |
| [CAMUS](https://www.creatis.insa-lyon.fr/Challenge/camus/) (500 patients) | External validation |

The datasets are **not** included in this repository. Download them under their research licences and place them in `data/`.

## Planned evaluation
MAE, RMSE, R² (EF regression) · Dice (segmentation) · AUC (EF < 50 %) · uncertainty–error correlation · parameters and inference time.
Target: match the published EchoNet-Dynamic benchmark (MAE ≈ 4.1 %) with a lighter, explainable model.

## Repository structure
```
docs/        Phase-I dissertation report (PDF + Word)
presentation/ Phase-I slides
assets/      Figures used in the report
src/         Code skeleton for Phase II
requirements.txt
```

## Status
- [x] Phase-I: literature review, problem identification, dataset study, architecture and evaluation design
- [ ] Phase-II: baseline reproduction, training, ablations, CAMUS validation, Streamlit demo

## Key references
- Ouyang et al., *Video-based AI for beat-to-beat assessment of cardiac function*, Nature, 2020.
- Leclerc et al., *Deep learning for segmentation using an open large-scale dataset in 2D echocardiography*, IEEE TMI, 2019.
- Tran et al., *A closer look at spatiotemporal convolutions for action recognition*, CVPR, 2018.
