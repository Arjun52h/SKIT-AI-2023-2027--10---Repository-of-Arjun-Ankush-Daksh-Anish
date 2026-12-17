cd root -> start-dfs.sh
jps
jps



export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
export HADOOP_HOME=$HOME/hadoop-3.4.2
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin


start-dfs.sh
jps
start-yarn.sh
jps

hdfs dfs -cat /ecommerce/output/user_product_counts/part-* | head -20 -> It is used to see the actual output produced by your Hadoop MapReduce job



=== Collaborative Recommendation Evaluation ===
Eligible test users: 17004
Users receiving recommendations: 8992
Total recommendations evaluated: 36746
Precision@5: 0.003505
Recall@5:    0.009098
HitRate@5:   0.016290
Coverage@5:  0.528817  by command  -- >>  python3 src/mapreduce/evaluate_collaborative.py



=== Training Data Validation ===
Total recommendations: 2281438
Already-seen products: 0
Unseen recommendations: 2281438
Unseen recommendation rate: 100.0 %   - >>  python3 src/mapreduce/validate_recommendations.py



  and we comapre which recommendation is effiecient


=== Popularity Baseline Evaluation ===
Training cutoff: 2015-09-01
Eligible test users: 14513
Users receiving recommendations: 14513
Total recommendations evaluated: 72565
Precision@5: 0.000551
Recall@5:    0.002178
HitRate@5:   0.002756
Coverage@5:  1.000000  python3 src/mapreduce/evaluate_baseline.py

Your collaborative model evaluated 17,004 users, but popularity evaluated only 14,513 users




12 dec k baad
 MULTI-USER RECOMMENDATION TEST
=============================================

User: 1
Interactions: 1
Status: SUCCESS
Recommendations: 5
Validation: PASSED

User: 1000306
Interactions: 169
Status: SUCCESS
Recommendations: 5
Validation: PASSED

User: shopsmart_1
Interactions: 1
Status: SUCCESS
Recommendations: 5
Validation: PASSED

User: unknown_test_user
Interactions: 0
Status: NO INTERACTION HISTORY
Recommendations: 0
Validation: NOT APPLICABLE (no recommendations)

=============================================
Multi-user testing completed!
Users tested: 4
Total recommendations: 15
Output: output/multi_user_test_recommendations.csv