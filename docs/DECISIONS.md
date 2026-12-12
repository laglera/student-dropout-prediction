# Decisions

Log of the key choices made in this project, why they were made and what was discarded.

## 1. Dataset

**Decision:** use OULAD (Open University Learning Analytics Dataset).

**Why:** it is real, documented and published (Scientific Data, 2017), and it includes
daily interaction data from the virtual learning environment. That makes it possible to
study how early dropout can be detected, not only whether it happens.

**Alternatives considered:**
- *Student Dropout & Academic Success (12k)* on Kaggle: discarded because it is synthetic.
  A quick baseline reached an AUC of 0.93 using enrolment data only, and logistic
  regression beat gradient boosting, which reflects how the generator was built rather
  than real student behaviour.
- *Predict Students' Dropout and Academic Success* (UCI, 4,424 students): real but small,
  single table and no time dimension.

## 2. Train / test split

**Decision:** train on the 2013 presentations (2013B, 2013J) and test on the 2014
presentations (2014B, 2014J).

**Why:** it reproduces how the model would be used in practice: a university trains on
past cohorts and predicts the next ones. A random split would let the model learn from
courses that happened after the ones it is predicting.

**Known consequence:** module CCC only runs in 2014, so it never appears in training.
It is also the module with the highest withdrawal rate (43–46 %). The test set therefore
also measures how well the model generalises to an unseen module. Results will be
reported per module so this effect is visible.

**Alternatives considered:**
- Train on 2013 + 2014B, test on 2014J: keeps the time order and includes CCC in
  training, but leaves a smaller test set.
- Random split across presentations: simplest, but less realistic because of the time
  leakage described above.

## Findings from the exploratory analysis

- 32,593 student enrolments. Final results: Pass 37.9 %, Withdrawn 31.2 %, Fail 21.6 %,
  Distinction 9.3 %. Withdrawal is common, so the classes are not extremely imbalanced.
- Withdrawal rate varies strongly by module: from 6.9 % (GGG 2013J) to 46.4 %
  (CCC 2014B). The module alone is already a strong predictor, so a module-only baseline
  is the first reference any model has to beat.
- Not every module runs in every presentation: AAA only in October (J), CCC only in
  2014, EEE and GGG not in 2013B.
