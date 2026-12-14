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

## 3. Students who withdraw before the course starts

**Decision:** exclude students whose unregistration date is on or before day 0 (the
course start).

**Why:** dropout only makes sense for students who actually started the course. These
students leave before there is any interaction or assessment data, so no early-warning
model based on course activity could ever flag them in time.

**Impact:** 3,097 enrolments removed (30.7 % of all unregistrations). The dataset goes
from 32,593 to 29,496 enrolments, and the withdrawal rate from 31.2 % to 24.0 %.

**Note:** the same rule extends to any prediction week: a model that predicts at week N
should only score students who are still enrolled at week N.

## 4. Prediction point and data cut-off

**Decision:** predict at a fixed week of the course, using only data available up to
that week, for every student. Start with week 4; once the pipeline works, repeat for
weeks 2, 4, 6 and 8 and compare.

**Why:** at prediction time the university does not yet know who will withdraw, so the
model can only see what has happened so far. Comparing several weeks answers the main
question of the project: how early can dropout be detected reliably. Predicting earlier
reaches more students but with less data; predicting later is more accurate but too late
for many of them (20 % of in-course withdrawals happen by week 2 and half by week 11).

**Rules:**
- Features are cut at the prediction week, never at each student's unregistration date.
  Cutting at the unregistration date would give withdrawn students artificially short
  activity histories and leak the outcome into the features.
- Only students still enrolled at the prediction week are scored (extends decision 3).

**Why the unregistration date cannot be used as a cut-off:** 952 of the 6,975 students
who withdrew after the course started (13.6 %) still have activity in the learning
platform after their recorded unregistration date, typically within 10 days. The date is
an administrative record, not the moment the student actually disengaged.

## 5. Target variable

**Decision:** predict whether a student is *at risk*, defined as finishing the course as
Withdrawn or Fail. Pass and Distinction are the negative class.

**Why:** from the university's point of view both groups need support, and in the first
weeks they behave similarly. Students who will fail are the least active from the start
(median of 103 clicks in weeks 1–4, 10.1 % with no clicks at all), while students who
will withdraw are still fairly active at that point (median 141) and disengage later.
A withdrawal-only target would treat future fails as "safe" students.

**Impact:** among students still enrolled at week 4, 44.2 % are at risk (12,168 of
27,553), so the classes are close to balanced.

**Follow-up:** results will also be broken down by Withdrawn and Fail, to check how many
of the future withdrawals the model actually catches.

**Alternatives considered:**
- Withdrawn only: closer to the project's original name, but ignores students who stay
  and fail.
- Three or four classes: more informative, but harder to act on and to evaluate.

## Findings from the exploratory analysis

- 32,593 student enrolments. Final results: Pass 37.9 %, Withdrawn 31.2 %, Fail 21.6 %,
  Distinction 9.3 %. Withdrawal is common, so the classes are not extremely imbalanced.
- Withdrawal rate varies strongly by module: from 6.9 % (GGG 2013J) to 46.4 %
  (CCC 2014B). The module alone is already a strong predictor, so a module-only baseline
  is the first reference any model has to beat.
- Not every module runs in every presentation: AAA only in October (J), CCC only in
  2014, EEE and GGG not in 2013B.
- Unregistration dates: median on day 27, so withdrawal concentrates early in the
  course. 30.7 % of unregistrations happen on or before day 0. The latest one is on
  day 444, beyond the length of any course, and is likely a data anomaly.
- Weekly unregistrations after the course starts peak sharply in week 2 (about 1,060,
  roughly 15 % of in-course withdrawals), compared with 200–370 in the surrounding weeks.
  Possible causes: students realising the workload after the first week, or an
  administrative or fee-related deadline. Not confirmed.
- Clicks in weeks 1–4 (students still enrolled at week 4), median by final result:
  Fail 103, Withdrawn 141, Pass 217, Distinction 299. About 1 % of Distinction students
  (around 30) had no clicks at all, so low activity is a signal, not a certainty.
  The trend of activity across weeks may matter more than the total.
- Average weekly clicks per student (students enrolled at week 4): future withdrawals are
  more active than future fails in weeks 1–5 (e.g. 56 vs 45 in week 1), the gap closes in
  weeks 6–10 and the lines cross around week 11. After that, Withdrawn keeps falling while
  Fail stabilises at 12–16 clicks. Students who fail are disengaged from the start;
  students who withdraw disengage progressively. Part of the late Withdrawn decline is
  mechanical (students who have left make no clicks).
- All groups share the same calendar pattern (a peak in week 3, a dip in weeks 11–12,
  likely assessments and holidays), so activity depends on the course calendar as well as
  on the student.

## Feature ideas (from the exploratory analysis)

All computed only with data up to the prediction week:

- Total clicks so far.
- Trend: clicks in the last week compared with the average of the previous weeks.
- Number of weeks with no clicks.
- Clicks relative to the average of the same course in the same week.
- Enrolment data from `student_info` (previous attempts, credits, education level...).
