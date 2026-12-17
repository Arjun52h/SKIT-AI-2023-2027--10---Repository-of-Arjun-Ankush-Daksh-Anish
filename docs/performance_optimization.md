
# Recommendation Engine Performance Optimization

## 1. Objective
Optimize the live Hadoop-based collaborative filtering recommendation engine while preserving the original recommendation results.

## 2. Baseline Performance

The original `recommend_live.py` script loaded the complete interaction dataset into memory using user-product and product-user dictionaries.

| Metric | Original |
|---|---:|
| Input records | 2,131,846 |
| Input file size | 33 MB |
| Execution time | 15.89 seconds |
| Peak memory usage | 547,676 KB |
| Recommendations generated | 5 |

## 3. Optimization Method

Created `recommend_live_optimized.py` using a three-pass file-reading approach:

1. Read the target user's interaction history.
2. Identify users who interacted with the target user's products.
3. Load complete interaction histories only for those candidate users.

This avoids loading the entire dataset into memory.

## 4. Optimized Performance

| Metric | Optimized |
|---|---:|
| Candidate users found | 65 |
| Similar users found | 38 |
| Top neighbors selected | 20 |
| Execution time | 2.98 seconds |
| Peak memory usage | 11,380 KB |
| Recommendations generated | 5 |

## 5. Performance Comparison

| Metric | Original | Optimized |
|---|---:|---:|
| Execution time | 15.89 s | 2.98 s |
| Peak memory | 547,676 KB | 11,380 KB |

### Improvements

- Execution time reduced by approximately 81%.
- Peak memory usage reduced by approximately 98%.
- Recommendation results remained unchanged.

## 6. Recommendation Validation

The optimized engine generated the following recommendations:

| Rank | Product ID | Score |
|---|---:|---:|
| 1 | 381539 | 1.5 |
| 2 | 312094 | 1.5 |
| 3 | 42210 | 1.5 |
| 4 | 128782 | 1.0 |
| 5 | 13852 | 1.0 |

Validation results:

- Exactly five recommendations generated.
- No previously interacted products recommended.
- Original and optimized output files compared using `diff`.
- No differences were found.
- Both scripts completed successfully with exit status 0.

## 7. Conclusion

The optimized recommendation engine significantly reduced execution time and memory consumption without changing recommendation results.

The three-pass approach makes the recommendation process more memory-efficient by processing only relevant candidate users instead of loading all user histories.

This optimization improves the efficiency of the live recommendation pipeline while preserving the existing Jaccard similarity-based recommendation logic.

