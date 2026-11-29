
# Sentiment Model Evaluation

## 1. Model Information

- Model: RoBERTa
- Pretrained Model: cardiffnlp/twitter-roberta-base-sentiment-latest
- Task: 3-Class Sentiment Classification
- Sentiment Categories: Positive, Negative, Neutral

## 2. Evaluation Dataset

A manually labelled sample of customer reviews was used to evaluate the model predictions.

- Total evaluated reviews: 43
- Positive samples: 34
- Negative samples: 9

Note: The 7 manually labelled Mixed reviews were not included in this 43-record evaluation.

## 3. Evaluation Results

| Metric | Result |
|---|---:|
| Evaluated Reviews | 43 |
| Correct Predictions | 40 |
| Incorrect Predictions | 3 |
| Accuracy | 93.02% |

## 4. Confusion Matrix

The recorded confusion matrix was:

```text
[[6, 3],
 [0, 34]]
```

## 5. Full Dataset Prediction Results

The trained sentiment pipeline was applied to 22,640 customer reviews.

| Sentiment | Count | Percentage |
|---|---:|---:|
| Positive | 17,837 | 78.79% |
| Negative | 3,557 | 15.71% |
| Neutral | 1,246 | 5.50% |
| **Total** | **22,640** | **100%** |

## 6. Conclusion

The RoBERTa model achieved 93.02% accuracy on the evaluated 43-review sample.

The model was subsequently used to classify the complete dataset and generate sentiment labels and confidence scores for customer feedback analysis.

Important: The 93.02% accuracy represents the evaluated sample, not the entire dataset.
