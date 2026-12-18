# Dimensionality Reduction Report

## 1. Objective
Apply PCA to reduce feature dimensions while
maintaining regression model performance.

## 2. Baseline Model
Best baseline model: Random Forest

## 3. Model Comparison

| Model | Features | RMSE | R2 |
|---|---:|---:|---:|
| Baseline | 28 | 0.7741 | 0.9995 |
| PCA 3 Components | 3 | 10.2541 | 0.9075 |
| PCA 95% Variance | 11 | 4.3429 | 0.9834 |

## 4. Feature Reduction

Original encoded features: 28

Components retaining 95% variance: 11

Dimensions removed: 17

Dimensionality reduction: 60.71%

## 5. Accuracy Analysis

The RMSE percentage change after applying
95% variance PCA is 461.02%.

## 6. Recommendation

PCA can reduce the dimensionality of model inputs.
However, its suitability for memory-constrained
devices depends on prediction accuracy, total
pipeline size and computational requirements.

## 7. Selected Model

Original Baseline

The selected model achieved the lowest test RMSE
among the three evaluated versions.
