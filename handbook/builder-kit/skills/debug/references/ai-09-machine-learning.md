<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 9 · Machine learning and deep learning: when you train the model yourself

*Parts 3–5 cover products built around a large language model you call. This part covers the rest of AI engineering: predicting numbers and categories from data, ranking, forecasting, and vision and audio models you train or fine-tune. The loop is the same (frame → baseline → measure → read failures → fix → re-measure). What's new is data splits, leakage, training, and drift.*

**Prince's note.** Google's Rules of Machine Learning put it bluntly: **keep the first model simple and get the infrastructure right** (Rule #4), and most gains come from good features, not clever algorithms. On ordinary tables of data, tree-based models (gradient boosting) still beat deep learning on most benchmarks *(Grinsztajn et al., NeurIPS 2022)*. And the most common reason an ML model looks great in testing and fails in production is **leakage**: the model saw information during training that it won't have when it's used for real.

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Feature** | One input column the model learns from (age, last purchase date, word counts) | Good features beat clever models |
| **Label / target** | The answer you want the model to predict, for past examples | No labels, no supervised ML |
| **Supervised / unsupervised** | Learning from examples with answers / finding structure without answers (clusters, anomalies) | Decides what data you need |
| **Classification / regression / ranking** | Predict a category / a number / an order | Decides the metric |
| **Train / validation / test split** | Data to learn from / data to tune choices on / data locked for the final score | The test part is used once (Part 5) |
| **Cross-validation (k-fold)** | Split the training data k ways; train k times, each time testing on a different part | A steadier score on small data |
| **Leakage** | Training data contains information not available at prediction time (future data, the answer in disguise) | Perfect test scores, useless model |
| **Point-in-time join** | Joining features as they were **at the moment** of each prediction, not as they are today | Prevents the most common leakage |
| **Overfitting / underfitting** | Memorises training data and fails on new data / too simple to learn the pattern | Train vs validation gap shows it |
| **Hyperparameter** | A setting you choose, not learned (tree depth, learning rate) | Tuned on validation, never on test |
| **Gradient boosting** | Many small decision trees, each correcting the last (XGBoost, LightGBM, CatBoost) | The default for tables |
| **Transfer learning / fine-tuning** | Start from a model trained on a big dataset; train a little more on yours | The default for images, text, audio |
| **Embedding** | A list of numbers representing an item (text, image, user) so similar items are close | Search, recommendations, features |
| **Precision / recall** | Of the items flagged, how many were right / of the right items, how many were flagged | Choose by the cost of each mistake |
| **PR-AUC / ROC-AUC** | Summary scores over all thresholds | PR-AUC is honest when positives are rare |
| **Threshold** | The score above which you act ("flag as fraud if > 0.8") | Chosen by business cost, not left at 0.5 |
| **Calibration** | Whether a predicted 70% really happens 70% of the time | Needed whenever people act on the probability |
| **Class imbalance** | One class is rare (fraud 0.1%) | Accuracy becomes meaningless |
| **Batch vs online serving** | Predict for everyone on a schedule / predict on request in milliseconds | Batch is cheaper and simpler |
| **Training–serving skew** | Features computed differently in training and in production | Silent accuracy loss |
| **Feature store** | One place that defines features once and serves them both for training and live | Removes skew at scale |
| **Drift** | The world changes: inputs (covariate drift), the share of each answer (prior drift), or the relationship itself (concept drift) | Models decay; you must watch and retrain |
| **PSI** | Population Stability Index: how much a feature's distribution moved | < 0.1 stable, 0.1–0.25 watch, > 0.25 significant |
| **Model registry** | A record of every trained model: data version, code version, metrics, who approved it | Rollback and audit |

---

## Step 0 · Do you need to train a model at all?

| Situation | Best choice | Why |
|---|---|---|
| A short rule does it, or errors are unacceptable | **Rules in code** | Cheapest, explainable *(Google Rule #1)* |
| Language task, few or no labels (under a few hundred) | **An LLM with a prompt and examples** (Part 3) | No training needed |
| Language task, thousands of labels, high volume or low latency | **Fine-tune a small text model**, or use an LLM to label data and train a small model on it | 10–100× cheaper per call |
| Table of data with a label (churn, fraud, price, risk) | **Gradient boosting** | Best on tables, fast on CPU |
| Images, audio, video | **A pretrained model, fine-tuned** | Learns from far fewer examples |
| Numbers over time | **Forecasting**: seasonal-naive baseline, then lag features + boosting | See below |
| "Show the right items to this user" | **Retrieval + ranking** (recommender) | See below |
| No labels; "find what's unusual" | **Anomaly detection** (rolling statistics, isolation forest) | See below |

**Don't use ML when:** a short rule works, there are no labels and no way to get them, nobody will act on the prediction, or a single error is unacceptable *(AIEFS ml-system-design)*.

## The ML lifecycle in eight steps
*(AIEFS ml-system-design; Google Rules of ML; Chip Huyen, Designing Machine Learning Systems)*

1. **Task.** Name the prediction, the thing it's about (a user, an order), the time horizon, and **the decision that uses it**. "Predict whether a customer cancels in the next 30 days, so the retention team calls the top 200 each week."
2. **Metrics before the model.** Offline metric (e.g. recall in the top 200), online metric (customers kept), business metric (revenue kept), guardrails (call-team capacity, fairness across groups).
3. **Baselines.** A trivial one (predict the most common answer), a heuristic (e.g. "no login in 14 days"), and the current system. **Set the minimum lift** that would justify the model.
4. **Data.** Where labels come from, how late they arrive, and that **every feature exists at prediction time**.
5. **Budgets.** Latency, peak requests per second, cost per day, how stale predictions may be.
6. **Shadow.** The model scores live traffic; nobody uses the output. Compare with what happened.
7. **Canary.** Real decisions for 1–5% of traffic. Roll back on any guardrail break.
8. **A/B test.** Random split of users; measure the business metric with a statistical test.

Then monitor, and retrain when drift or decay says so.

## Data, labels and splits: where most ML projects fail

**Labels:**
- Write down exactly how a label is defined ("cancelled = no active subscription 30 days after the prediction date").
- Check label quality on 100 random examples by hand. Noisy labels cap your accuracy.
- Labels that arrive late (a loan defaults after a year) mean you can only evaluate on old data. Plan for it.

**Splits:**

| Data | Split by | Why |
|---|---|---|
| Independent rows (separate images) | Random, stratified by class | Fine when rows don't influence each other |
| Several rows per user, patient, or document | **Group**: all rows of one user in one split | Otherwise the model recognises the user, not the pattern |
| Anything over time (most business data) | **Time**: train on the past, test on the most recent period | Random splits leak the future |

- Typical sizes: train 60–80%, validation 10–20%, test 10–20%. Hold out **the newest** period as test.
- The test set is locked and used once (Part 5).

**Leakage checklist** (run it on every feature):
- Was this value known **at the moment of prediction**? Use point-in-time joins.
- Is it the label in disguise? ("refund issued" predicting "customer complained")
- Was it computed using the whole dataset (scaling, target averages) before the split? Fit preprocessing **on training data only**, inside a pipeline.
- Do duplicates or near-duplicates appear in both train and test?
- **A score that looks too good is a bug until proven otherwise.**

## Models by data type: the default and when to move on

| Data | Start with (baseline) | Then the default | Move on only when |
|---|---|---|---|
| **Table** (rows and columns) | Logistic / linear regression | **Gradient boosting**: LightGBM, XGBoost, CatBoost (CatBoost for many categorical columns) | Very large data with text/images mixed in → a neural net with embeddings |
| **Text classification** | TF-IDF + logistic regression (or Naive Bayes under ~10k examples) | Fine-tune a small encoder model (BERT-family), or an LLM with examples if labels are few | Many labels and high volume → distil an LLM's labels into a small model |
| **Images** | A pretrained model as a fixed feature extractor + a simple classifier ("linear probe") | **Fine-tune a pretrained backbone** (ResNet, EfficientNet, ViT via `timm`) | Detection → YOLO-family; segmentation → U-Net with pretrained encoder; zero-shot → CLIP |
| **Time series** | Last value; **seasonal naive** (same day last week) | Lag and rolling features + gradient boosting; ETS/ARIMA for a single series | Thousands of related series, long history → neural forecasters |
| **Audio / speech** | — | A pretrained speech model (Whisper-family) for transcription; fine-tune for accents or vocabulary | Real-time voice → streaming speech models |
| **Recommendations** | Most popular items; "people who bought X bought Y" | Two stages: **retrieve** a few hundred candidates (embeddings, two-tower model), then **rank** them (gradient boosting or a neural ranker) | Large scale, real-time signals |
| **Anomalies** (no labels) | Rolling mean ± k standard deviations; z-scores | Isolation forest; per-segment baselines with time features | Labels accumulate → switch to supervised |

*(Model comparison: AIEFS ml-model-comparison, time-series, computer-vision. Two-stage recommenders: Covington et al., "Deep Neural Networks for YouTube Recommendations", 2016.)*

## Metrics: match the decision, not the textbook

| Task | Report | Watch out |
|---|---|---|
| Classification, balanced | Accuracy, F1, confusion matrix | — |
| Classification, rare positives (fraud, defects) | **Precision and recall at the threshold you'll use**, PR-AUC | Accuracy of 99.9% can mean "never flags anything" |
| Probabilities people act on | Calibration curve, Brier score | Many models are over-confident; calibrate on validation data |
| Regression | MAE (easy to explain), RMSE (punishes big errors) | Skewed targets (revenue): model in log space |
| Forecasting | MAE vs seasonal naive; MAPE only if no zeros | If you don't beat seasonal naive, there's a bug or no signal |
| Ranking / recommendations | Recall@k for retrieval; NDCG@k for ranking; online: clicks, conversions | Offline gains don't always hold online: A/B test |
| Detection / segmentation | mAP@0.5:0.95; IoU or Dice per class | Report per class; the average hides the weak class |

**Choose the threshold by cost:** write down the cost of a false alarm and of a miss, and pick the threshold that minimises total cost on validation data. Report results **per segment** (region, customer type, device), and check fairness across groups where people are affected.

## Training neural networks: the recipe
*(Karpathy, "A Recipe for Training Neural Networks", 2019; AIEFS nn-debugging)*

1. **Look at the data first.** Dozens of examples, by hand: duplicates, wrong labels, odd sizes.
2. **Start from a pretrained model**, with standard settings. Don't design an architecture.
3. **Get a dumb baseline working end to end**, with a fixed random seed.
4. **Overfit one small batch.** If the model can't reach near-zero loss on 10 examples, there's a bug.
5. **Then generalise:** more data and augmentation first; then dropout and weight decay.
6. **Tune the learning rate first**; it matters more than anything else. Use a schedule (warmup + cosine decay).
7. **Squeeze:** longer training, ensembles, test-time augmentation, only when the basics work.

**Symptom → cause → first fix:**

| Symptom | Likely cause | First fix |
|---|---|---|
| Loss stuck at the "random guess" value | Data or label pipeline broken | Inspect batches; check labels line up with inputs |
| Loss becomes NaN after a few steps | Learning rate too high | Divide it by 10; add gradient clipping |
| Loss NaN immediately | log(0) or divide by zero | Add a small epsilon |
| Training good, validation bad | Overfitting | More data, augmentation, weight decay, early stopping |
| Both bad, near chance | Model learns nothing | Overfit-one-batch test; check `requires_grad`, frozen layers |
| Results change run to run | No seed, data order, GPU nondeterminism | Fix seeds; run 3 times and report the spread |
| Test accuracy jumps around | Forgot `model.eval()` / `torch.no_grad()` at test time | Add them |
| Garbage outputs from a pretrained image model, no error | Wrong preprocessing (0–255 not scaled, BGR vs RGB, wrong mean/std) | Match the model's training preprocessing exactly |

## Tuning and tracking experiments
- **Tune on validation, never on test.** Random search or Bayesian search (Optuna) with a fixed budget beats hand-tweaking.
- **Track every run:** data version (hash), code commit, parameters, metrics, and the trained model file. Tools: MLflow or Weights & Biases. At size S, a CSV row per run is enough.
- **Count your trials.** The best of 50 runs on a small validation set is optimistic (Part 5).

## Serving: batch first
| Choose | When | Cost shape |
|---|---|---|
| **Batch**: score everyone on a schedule, store results, look them up | Predictions can be hours old (daily churn scores, weekly forecasts) | Pay per run; simplest |
| **Online**: score on request | The input only exists at request time (fraud on a payment, search ranking) | Pay for servers even when idle; needs latency budgets |

- Package the model with its preprocessing as **one pipeline** (scikit-learn `Pipeline`, or one exported model file), so training and serving run the same code.
- **Log the features used at serving time,** and train the next model from those logs *(Google Rule #29)*. This removes training–serving skew.
- Always have a **fallback**: the heuristic baseline, or the last good batch of scores, if the model service fails.
- Register every model (version, data hash, metrics, approver). Rollback = point back to the previous version.

## Monitoring and drift

| Drift | What changed | What sees it |
|---|---|---|
| Covariate | The inputs (new customer types) | Input monitors: PSI, KS test per feature |
| Prior | The share of each answer (more fraud this month) | Prediction monitors |
| Concept | The relationship itself (what predicts churn changed) | **Only outcome monitors**, once labels arrive |

- PSI thresholds: below 0.1 stable; 0.1–0.25 watch; above 0.25 significant *(AIEFS ml-system-design)*.
- Many features checked hourly produce false alarms. Require a real effect size and a drift that persists for 2+ windows before alerting.
- **Inputs drift but accuracy holds:** usually do nothing; watch outcomes.
- **Accuracy drops, inputs look the same:** concept drift. Get fresh labels; retrain.
- **Retraining:** on a schedule matched to how fast your world changes, or on a drift trigger. A retrained model goes through shadow → canary like any other change.
- **Feedback loops:** if the model's decisions change the data it learns from (you only see outcomes for loans you approved), keep a small random holdout that never gets the model's decision.

## Compute for training
| Job | Typical hardware |
|---|---|
| Gradient boosting, up to tens of millions of rows | CPU; a laptop handles millions |
| Fine-tuning an image or small text model | One GPU (16–24 GB), minutes to hours |
| Fine-tuning a 7–8B LLM with LoRA/QLoRA | One 24–48 GB GPU (Part 4) |
| Training a large model from scratch | Almost never worth it; see BloombergGPT in Part 7 |

## The size dial for ML

| | S: a model for yourself | M: a model in a product | L–XL: models at scale |
|---|---|---|---|
| **Data** | A CSV/Parquet snapshot, hashed | Versioned datasets, point-in-time joins, quality checks | Feature store, data contracts, label pipelines |
| **Training** | A notebook turned into a script, fixed seed | Reproducible training script, tracked runs (MLflow) | Scheduled training pipelines, hyperparameter search at scale |
| **Serving** | Batch scores in a file or table | Batch, or an online endpoint with a fallback | Online + batch, model registry, canary, A/B |
| **Monitoring** | Re-check accuracy monthly | Input drift, prediction distribution, outcome metrics | Per-segment dashboards, drift alerts, automated retrain with approval |
| **Governance** | — | Model card: data, metrics, limits | + fairness review, audit trail, regulator-ready documentation |

## Costly ML mistakes
1. Leakage: random splits on time data, features from the future, preprocessing fit on all data.
2. No baseline, so "85% accuracy" means nothing (the majority class might be 84%).
3. Accuracy on imbalanced data.
4. Leaving the threshold at 0.5.
5. Deep learning on a table where gradient boosting would win in an afternoon.
6. Training a model from scratch instead of fine-tuning a pretrained one.
7. Two code paths for features (training vs serving).
8. No monitoring; the model decays for months unnoticed.
9. Tuning on the test set, or reporting the best of many runs without saying so.
10. ML where a rule would do *(Google Rule #1)*.

Sources: Google, "Rules of Machine Learning" (Zinkevich); Sculley et al., "Hidden Technical Debt in ML Systems" (2015); Grinsztajn et al., "Why do tree-based models still outperform deep learning on tabular data?" (NeurIPS 2022); Karpathy, "A Recipe for Training Neural Networks" (2019); Covington et al., YouTube recommendations (2016); Chip Huyen, *Designing Machine Learning Systems* (2022); AIEFS ml-system-design, ml-model-comparison, time-series, computer-vision, nn-debugging.
