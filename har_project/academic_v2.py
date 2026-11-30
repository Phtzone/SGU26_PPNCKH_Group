"""Protocol 2.0 academic extension: E3 (561-feature baselines), E4a (statistical tests), E5 (embeddings & calibration).

Never modifies the locked Protocol 1.0 `results/` directory. All outputs are written to a separate directory.
"""
import argparse
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
os.environ.setdefault("TF_ENABLE_ONEDNN_OPTS", "0")
os.environ.setdefault("MPLCONFIGDIR", str(Path.cwd() / ".cache" / "matplotlib"))

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.manifold import TSNE
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from .data import ACTIVITIES, file_hash, write_json
from .experiment import classification_metrics
from .finalization import SEEDS, verify_results

SITTING_ID = ACTIVITIES.index("SITTING")
STANDING_ID = ACTIVITIES.index("STANDING")


def load_handcrafted_features(data_root="Dataset/UCI HAR Dataset", results_root="results"):
    """Load official 561 handcrafted features aligned strictly to Protocol 1.0 subject-disjoint split."""
    data_root = Path(data_root)
    results_root = Path(results_root)
    split = json.loads((results_root / "split.json").read_text(encoding="utf-8"))
    fit_idx = np.asarray(split["fit_train_indices_in_official_train"], dtype=np.int64)
    val_idx = np.asarray(split["validation_indices_in_official_train"], dtype=np.int64)

    x_train_all = np.loadtxt(data_root / "train" / "X_train.txt", dtype=np.float64)
    y_train_all = np.loadtxt(data_root / "train" / "y_train.txt", dtype=np.int64) - 1
    sub_train_all = np.loadtxt(data_root / "train" / "subject_train.txt", dtype=np.int64)

    x_test_raw = np.loadtxt(data_root / "test" / "X_test.txt", dtype=np.float64)
    y_test = np.loadtxt(data_root / "test" / "y_test.txt", dtype=np.int64) - 1
    sub_test = np.loadtxt(data_root / "test" / "subject_test.txt", dtype=np.int64)

    if x_train_all.shape[1] != 561 or x_test_raw.shape[1] != 561:
        raise ValueError(f"Expected 561 features, got {x_train_all.shape[1]} and {x_test_raw.shape[1]}")

    x_fit_raw, y_fit, sub_fit = x_train_all[fit_idx], y_train_all[fit_idx], sub_train_all[fit_idx]
    x_val_raw, y_val, sub_val = x_train_all[val_idx], y_train_all[val_idx], sub_train_all[val_idx]

    # Verify exact alignment with Protocol 1.0 prepared dataset
    with np.load(results_root / "prepared" / "dataset.npz") as arrays:
        np.testing.assert_array_equal(y_fit, arrays["y_train"])
        np.testing.assert_array_equal(y_val, arrays["y_validation"])
        np.testing.assert_array_equal(y_test, arrays["y_test"])
        np.testing.assert_array_equal(sub_fit, arrays["subject_train"])
        np.testing.assert_array_equal(sub_val, arrays["subject_validation"])
        np.testing.assert_array_equal(sub_test, arrays["subject_test"])

    # Verify strict subject disjointness
    s_fit, s_val, s_test = set(sub_fit.tolist()), set(sub_val.tolist()), set(sub_test.tolist())
    if (s_fit & s_val) or (s_fit & s_test) or (s_val & s_test):
        raise ValueError("Subject overlap detected across fit-train, validation, and test splits")

    # Fit StandardScaler strictly on fit-train only
    scaler = StandardScaler()
    x_fit = scaler.fit_transform(x_fit_raw)
    x_val = scaler.transform(x_val_raw)
    x_test = scaler.transform(x_test_raw)

    return {
        "x_fit": x_fit, "y_fit": y_fit, "sub_fit": sub_fit,
        "x_val": x_val, "y_val": y_val, "sub_val": sub_val,
        "x_test": x_test, "y_test": y_test, "sub_test": sub_test,
    }


def select_grid_winner(records):
    """Select best validation config by Macro-F1 (rounded to 4 decimals), tie-breaking by lower complexity."""
    if not records:
        raise ValueError("Empty grid records")
    ranked = [(-round(float(r["val_macro_f1"]), 4), float(r["complexity"]), str(r["config_label"]), r) for r in records]
    return min(ranked, key=lambda item: item[:3])[3]


def _sitting_standing_errors(confusion_matrix):
    cm = np.asarray(confusion_matrix)
    return int(cm[SITTING_ID, STANDING_ID] + cm[STANDING_ID, SITTING_ID])


def run_e3_baselines(data_root="Dataset/UCI HAR Dataset", results_root="results", output_root="results_academic_v2"):
    """Train RBF-SVM and Random Forest on 561 features using validation-only model selection, then score test once."""
    output_root = Path(output_root)
    output_root.mkdir(parents=True, exist_ok=True)
    data = load_handcrafted_features(data_root, results_root)
    x_fit, y_fit = data["x_fit"], data["y_fit"]
    x_val, y_val = data["x_val"], data["y_val"]
    x_test, y_test, sub_test = data["x_test"], data["y_test"], data["sub_test"]

    grid_rows = []

    # 1. RBF-SVM validation grid
    svm_candidates = []
    for c_val in (0.1, 1.0, 10.0, 50.0):
        for gamma_val in ("scale", 0.001):
            t0 = time.perf_counter()
            clf = SVC(kernel="rbf", C=c_val, gamma=gamma_val)
            clf.fit(x_fit, y_fit)
            train_sec = time.perf_counter() - t0
            val_pred = clf.predict(x_val)
            val_m = classification_metrics(y_val, val_pred)
            print(f"[E3] SVM C={c_val} gamma={gamma_val}: val_f1={val_m['macro_f1']:.4f} ({train_sec:.1f}s)", flush=True)
            row = {
                "model": "rbf_svm",
                "config_label": f"C={c_val},gamma={gamma_val}",
                "C": c_val,
                "gamma": str(gamma_val),
                "n_estimators": None,
                "max_depth": None,
                "min_samples_leaf": None,
                "val_accuracy": val_m["accuracy"],
                "val_macro_f1": val_m["macro_f1"],
                "train_seconds": train_sec,
                "complexity": float(c_val),
            }
            grid_rows.append(row)
            svm_candidates.append(row)

    best_svm_cfg = select_grid_winner(svm_candidates)
    best_gamma = best_svm_cfg["gamma"] if best_svm_cfg["gamma"] == "scale" else float(best_svm_cfg["gamma"])

    # 2. Random Forest validation grid (seed 42 for selection; selected config evaluated across all 3 seeds)
    rf_candidates = []
    for n_est in (100, 200):
        for max_depth in (None, 20):
            t0 = time.perf_counter()
            rf = RandomForestClassifier(
                n_estimators=n_est, max_depth=max_depth, min_samples_leaf=1,
                random_state=42, n_jobs=-1,
            )
            rf.fit(x_fit, y_fit)
            train_sec = time.perf_counter() - t0
            val_m = classification_metrics(y_val, rf.predict(x_val))
            print(f"[E3] RF n={n_est} depth={max_depth}: val_f1={val_m['macro_f1']:.4f} ({train_sec:.1f}s)", flush=True)
            row = {
                "model": "random_forest",
                "config_label": f"n={n_est},depth={max_depth},leaf=1",
                "C": None,
                "gamma": None,
                "n_estimators": n_est,
                "max_depth": "None" if max_depth is None else str(max_depth),
                "min_samples_leaf": 1,
                "val_accuracy": val_m["accuracy"],
                "val_macro_f1": val_m["macro_f1"],
                "train_seconds": train_sec,
                "complexity": float(n_est),
            }
            grid_rows.append(row)
            rf_candidates.append(row)

    best_rf_cfg = select_grid_winner(rf_candidates)
    best_rf_depth = None if best_rf_cfg["max_depth"] == "None" else int(best_rf_cfg["max_depth"])

    pd.DataFrame(grid_rows).to_csv(output_root / "e3_validation_grid.csv", index=False)

    # 3. One-shot test evaluation for selected SVM and RF
    per_run_rows = []
    class_rows = []
    subject_rows = []

    # Evaluate selected RBF-SVM
    t0 = time.perf_counter()
    svm_model = SVC(kernel="rbf", C=float(best_svm_cfg["C"]), gamma=best_gamma)
    svm_model.fit(x_fit, y_fit)
    svm_train_sec = time.perf_counter() - t0
    svm_pred = svm_model.predict(x_test)
    svm_m = classification_metrics(y_test, svm_pred)
    pd.DataFrame({
        "sample_index": np.arange(len(y_test)),
        "subject_id": sub_test,
        "y_true": y_test,
        "y_pred": svm_pred,
    }).to_csv(output_root / "e3_svm_test_predictions.csv", index=False)

    per_run_rows.append({
        "model": "rbf_svm",
        "feature_set": "561_handcrafted",
        "seed": 42,
        "config": best_svm_cfg["config_label"],
        "val_accuracy": best_svm_cfg["val_accuracy"],
        "val_macro_f1": best_svm_cfg["val_macro_f1"],
        "test_accuracy": svm_m["accuracy"],
        "test_macro_f1": svm_m["macro_f1"],
        "sitting_standing_errors": _sitting_standing_errors(svm_m["confusion_matrix"]),
        "total_errors": int(np.sum(svm_pred != y_test)),
        "training_seconds": svm_train_sec,
    })
    for act in ACTIVITIES:
        class_rows.append({"model": "rbf_svm", "seed": 42, "activity": act, **svm_m["report"][act]})
    for subj in np.unique(sub_test):
        mask = sub_test == subj
        sm = classification_metrics(y_test[mask], svm_pred[mask])
        subject_rows.append({"model": "rbf_svm", "seed": 42, "subject_id": int(subj), "samples": int(mask.sum()), "accuracy": sm["accuracy"], "macro_f1": sm["macro_f1"]})

    # Evaluate selected Random Forest across 3 seeds
    for seed in SEEDS:
        t0 = time.perf_counter()
        rf_model = RandomForestClassifier(
            n_estimators=int(best_rf_cfg["n_estimators"]),
            max_depth=best_rf_depth,
            min_samples_leaf=int(best_rf_cfg["min_samples_leaf"]),
            random_state=seed,
            n_jobs=4,
        )
        rf_model.fit(x_fit, y_fit)
        rf_train_sec = time.perf_counter() - t0
        rf_val_m = classification_metrics(y_val, rf_model.predict(x_val))
        rf_pred = rf_model.predict(x_test)
        rf_m = classification_metrics(y_test, rf_pred)
        pd.DataFrame({
            "sample_index": np.arange(len(y_test)),
            "subject_id": sub_test,
            "y_true": y_test,
            "y_pred": rf_pred,
        }).to_csv(output_root / f"e3_rf_seed{seed}_test_predictions.csv", index=False)

        per_run_rows.append({
            "model": "random_forest",
            "feature_set": "561_handcrafted",
            "seed": seed,
            "config": best_rf_cfg["config_label"],
            "val_accuracy": rf_val_m["accuracy"],
            "val_macro_f1": rf_val_m["macro_f1"],
            "test_accuracy": rf_m["accuracy"],
            "test_macro_f1": rf_m["macro_f1"],
            "sitting_standing_errors": _sitting_standing_errors(rf_m["confusion_matrix"]),
            "total_errors": int(np.sum(rf_pred != y_test)),
            "training_seconds": rf_train_sec,
        })
        for act in ACTIVITIES:
            class_rows.append({"model": "random_forest", "seed": seed, "activity": act, **rf_m["report"][act]})
        for subj in np.unique(sub_test):
            mask = sub_test == subj
            sm = classification_metrics(y_test[mask], rf_pred[mask])
            subject_rows.append({"model": "random_forest", "seed": seed, "subject_id": int(subj), "samples": int(mask.sum()), "accuracy": sm["accuracy"], "macro_f1": sm["macro_f1"]})

    # Combine with locked Protocol 1.0 results for unified comparison table
    results_root = Path(results_root)
    p1_test = pd.read_csv(results_root / "metrics_per_run.csv")
    p1_val = pd.read_csv(results_root / "validation_metrics_per_run.csv")
    p1_err = pd.read_csv(results_root / "test_error_pairs.csv")
    p1_base = json.loads((results_root / "baseline_test_metrics.json").read_text(encoding="utf-8"))

    all_runs = list(per_run_rows)
    for _, row in p1_test.iterrows():
        m, s = row["model"], int(row["seed"])
        vrow = p1_val[(p1_val.model == m) & (p1_val.seed == s)].iloc[0]
        ss_err = p1_err[(p1_err.model == m) & (p1_err.seed == s) & (p1_err.class_a == "SITTING") & (p1_err.class_b == "STANDING")]["total_errors"].iloc[0]
        pred_df = pd.read_csv(results_root / "runs" / f"{m}_seed{s}" / "test_predictions.csv")
        all_runs.append({
            "model": m,
            "feature_set": "9ch_raw_inertial",
            "seed": s,
            "config": "protocol_1.0_locked",
            "val_accuracy": float(vrow["accuracy"]),
            "val_macro_f1": float(vrow["macro_f1"]),
            "test_accuracy": float(row["accuracy"]),
            "test_macro_f1": float(row["macro_f1"]),
            "sitting_standing_errors": int(ss_err),
            "total_errors": int((pred_df["y_pred"] != pred_df["y_true"]).sum()),
            "training_seconds": float(row["training_seconds"]),
        })

    all_runs_df = pd.DataFrame(all_runs)
    all_runs_df.to_csv(output_root / "e3_test_per_run.csv", index=False)

    summary_rows = [{
        "model": "majority_baseline",
        "feature_set": "fit_train_prior",
        "n_runs": 1,
        "test_accuracy_mean": float(p1_base["accuracy"]),
        "test_accuracy_std": 0.0,
        "test_macro_f1_mean": float(p1_base["macro_f1"]),
        "test_macro_f1_std": 0.0,
        "sitting_standing_errors_mean": 0.0,
        "total_errors_mean": float(len(y_test) - round(p1_base["accuracy"] * len(y_test))),
        "training_seconds_mean": 0.0,
    }]
    for model_name in ("cnn_a", "cnn_b", "cnn_c", "random_forest", "rbf_svm"):
        sub = all_runs_df[all_runs_df.model == model_name]
        summary_rows.append({
            "model": model_name,
            "feature_set": sub["feature_set"].iloc[0],
            "n_runs": int(len(sub)),
            "test_accuracy_mean": float(sub["test_accuracy"].mean()),
            "test_accuracy_std": float(sub["test_accuracy"].std(ddof=1)) if len(sub) > 1 else 0.0,
            "test_macro_f1_mean": float(sub["test_macro_f1"].mean()),
            "test_macro_f1_std": float(sub["test_macro_f1"].std(ddof=1)) if len(sub) > 1 else 0.0,
            "sitting_standing_errors_mean": float(sub["sitting_standing_errors"].mean()),
            "total_errors_mean": float(sub["total_errors"].mean()),
            "training_seconds_mean": float(sub["training_seconds"].mean()),
        })

    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(output_root / "e3_test_summary.csv", index=False)
    pd.DataFrame(class_rows).to_csv(output_root / "e3_class_metrics.csv", index=False)
    pd.DataFrame(subject_rows).to_csv(output_root / "e3_subject_metrics.csv", index=False)
    return summary_df


def mcnemar_test(y_true, pred_a, pred_b):
    """Two-sided McNemar test on paired binary correctness vectors."""
    y_true = np.asarray(y_true)
    correct_a = np.asarray(pred_a) == y_true
    correct_b = np.asarray(pred_b) == y_true
    b = int(np.sum(correct_a & (~correct_b)))  # A right, B wrong
    c = int(np.sum((~correct_a) & correct_b))  # A wrong, B right
    n_disc = b + c
    if n_disc == 0:
        return {"b_a_right_b_wrong": b, "c_a_wrong_b_right": c, "statistic": 0.0, "p_value": 1.0, "method": "exact_zero_discordant"}
    if n_disc < 25:
        p = float(stats.binomtest(min(b, c), n_disc, 0.5, alternative="two-sided").pvalue)
        return {"b_a_right_b_wrong": b, "c_a_wrong_b_right": c, "statistic": float(min(b, c)), "p_value": p, "method": "exact_binomial"}
    stat = float(((abs(b - c) - 1.0) ** 2) / n_disc)
    p = float(stats.chi2.sf(stat, df=1))
    return {"b_a_right_b_wrong": b, "c_a_wrong_b_right": c, "statistic": stat, "p_value": p, "method": "chi2_continuity_corrected"}


def wilcoxon_subject_test(acc_a, acc_b):
    """Two-sided Wilcoxon signed-rank test on paired subject-level accuracies."""
    acc_a = np.asarray(acc_a, dtype=np.float64)
    acc_b = np.asarray(acc_b, dtype=np.float64)
    diffs = acc_a - acc_b
    if np.allclose(diffs, 0.0):
        return {"n_subjects": int(len(diffs)), "mean_diff": 0.0, "statistic": 0.0, "p_value": 1.0}
    res = stats.wilcoxon(acc_a, acc_b, alternative="two-sided", zero_method="wilcox")
    return {
        "n_subjects": int(len(diffs)),
        "mean_diff": float(np.mean(diffs)),
        "statistic": float(res.statistic),
        "p_value": float(res.pvalue),
    }


def run_e4_statistical_tests(results_root="results", output_root="results_academic_v2"):
    """Run paired McNemar (window-level) and Wilcoxon (subject-level) tests comparing CNN-B to peers."""
    results_root = Path(results_root)
    output_root = Path(output_root)

    # Load window-level predictions (seed 42 primary run for CNN/RF, deterministic for SVM)
    preds = {
        "cnn_a": pd.read_csv(results_root / "runs/cnn_a_seed42/test_predictions.csv"),
        "cnn_b": pd.read_csv(results_root / "runs/cnn_b_seed42/test_predictions.csv"),
        "cnn_c": pd.read_csv(results_root / "runs/cnn_c_seed42/test_predictions.csv"),
        "rbf_svm": pd.read_csv(output_root / "e3_svm_test_predictions.csv"),
        "random_forest": pd.read_csv(output_root / "e3_rf_seed42_test_predictions.csv"),
    }
    y_true = preds["cnn_b"]["y_true"].to_numpy()

    # Load subject-level mean accuracies across 3 seeds (or 1 run for deterministic SVM)
    p1_subj = pd.read_csv(results_root / "test_subject_metrics.csv")
    e3_subj = pd.read_csv(output_root / "e3_subject_metrics.csv")
    subj_all = pd.concat([p1_subj, e3_subj], ignore_index=True)
    subj_means = subj_all.groupby(["model", "subject_id"])["accuracy"].mean().unstack(level=0)

    comparisons = [
        ("cnn_b", "cnn_a"),
        ("cnn_b", "cnn_c"),
        ("cnn_b", "random_forest"),
        ("cnn_b", "rbf_svm"),
        ("rbf_svm", "random_forest"),
    ]
    rows = []
    for model_a, model_b in comparisons:
        mc = mcnemar_test(y_true, preds[model_a]["y_pred"].to_numpy(), preds[model_b]["y_pred"].to_numpy())
        wc = wilcoxon_subject_test(subj_means[model_a].to_numpy(), subj_means[model_b].to_numpy())
        rows.append({
            "model_a": model_a,
            "model_b": model_b,
            "mcnemar_b_a_right_b_wrong": mc["b_a_right_b_wrong"],
            "mcnemar_c_a_wrong_b_right": mc["c_a_wrong_b_right"],
            "mcnemar_stat": mc["statistic"],
            "mcnemar_p_value": mc["p_value"],
            "mcnemar_method": mc["method"],
            "wilcoxon_n_subjects": wc["n_subjects"],
            "wilcoxon_mean_subject_acc_diff": wc["mean_diff"],
            "wilcoxon_stat": wc["statistic"],
            "wilcoxon_p_value": wc["p_value"],
        })

    df = pd.DataFrame(rows)
    df.to_csv(output_root / "e4_statistical_tests.csv", index=False)
    return df


def expected_calibration_error(y_true, probabilities, n_bins=10):
    """Compute Expected Calibration Error (ECE) and per-bin reliability statistics."""
    y_true = np.asarray(y_true)
    probs = np.asarray(probabilities, dtype=np.float64)
    confidences = probs.max(axis=1)
    predictions = probs.argmax(axis=1)
    correct = (predictions == y_true).astype(np.float64)

    bin_edges = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    bins = []
    n = len(y_true)
    for i in range(n_bins):
        low, high = bin_edges[i], bin_edges[i + 1]
        if i == 0:
            mask = (confidences >= low) & (confidences <= high)
        else:
            mask = (confidences > low) & (confidences <= high)
        count = int(mask.sum())
        if count > 0:
            bin_acc = float(correct[mask].mean())
            bin_conf = float(confidences[mask].mean())
            ece += (count / n) * abs(bin_acc - bin_conf)
        else:
            bin_acc, bin_conf = np.nan, np.nan
        bins.append({
            "bin_low": float(low), "bin_high": float(high),
            "count": count, "accuracy": bin_acc, "confidence": bin_conf,
        })
    return float(ece), bins


def run_e5_embeddings_and_confidence(results_root="results", output_root="results_academic_v2"):
    """Analyze CNN-B confidence/ECE from saved test CSVs and extract GAP embeddings from locked seed-42 model."""
    results_root = Path(results_root)
    output_root = Path(output_root)

    # 1. Confidence & ECE across all 3 seeds of CNN-B (from saved test_predictions.csv)
    conf_rows = []
    seed42_bins = None
    for seed in SEEDS:
        df = pd.read_csv(results_root / f"runs/cnn_b_seed{seed}/test_predictions.csv")
        probs = df[[f"p_{act}" for act in ACTIVITIES]].to_numpy()
        y_true = df["y_true"].to_numpy()
        y_pred = df["y_pred"].to_numpy()
        conf = probs.max(axis=1)

        correct_mask = y_true == y_pred
        ss_err_mask = ((y_true == SITTING_ID) & (y_pred == STANDING_ID)) | ((y_true == STANDING_ID) & (y_pred == SITTING_ID))
        other_err_mask = (~correct_mask) & (~ss_err_mask)

        ece, bins = expected_calibration_error(y_true, probs, n_bins=10)
        if seed == 42:
            seed42_bins = bins

        conf_rows.append({
            "seed": seed,
            "ece_10bins": ece,
            "mean_conf_correct": float(conf[correct_mask].mean()),
            "mean_conf_sitting_standing_err": float(conf[ss_err_mask].mean()) if ss_err_mask.any() else np.nan,
            "pct_ss_err_conf_ge_80": float((conf[ss_err_mask] >= 0.80).mean() * 100.0) if ss_err_mask.any() else np.nan,
            "mean_conf_other_err": float(conf[other_err_mask].mean()) if other_err_mask.any() else np.nan,
            "n_correct": int(correct_mask.sum()),
            "n_ss_err": int(ss_err_mask.sum()),
            "n_other_err": int(other_err_mask.sum()),
        })

    conf_df = pd.DataFrame(conf_rows)
    conf_df.to_csv(output_root / "e5_confidence_summary.csv", index=False)
    pd.DataFrame(seed42_bins).to_csv(output_root / "e5_reliability_bins_seed42.csv", index=False)

    # 2. Extract 128-dim GlobalAveragePooling1D embeddings from locked CNN-B seed 42 checkpoint
    import tensorflow as tf

    tf.keras.backend.clear_session()
    model = tf.keras.models.load_model(results_root / "runs/cnn_b_seed42/model.keras")
    gap_layer = None
    for layer in model.layers:
        if isinstance(layer, tf.keras.layers.GlobalAveragePooling1D):
            gap_layer = layer
            break
    if gap_layer is None:
        raise ValueError("GlobalAveragePooling1D layer not found in CNN-B")

    with np.load(results_root / "prepared/dataset.npz") as arrays:
        x_test = arrays["x_test"]
        y_test = arrays["y_test"]
        sub_test = arrays["subject_test"]

    # Build functional feature extractor up to GlobalAveragePooling1D
    inp = tf.keras.Input(shape=(128, 9))
    x = inp
    for layer in model.layers:
        x = layer(x)
        if layer is gap_layer:
            break
    extractor = tf.keras.Model(inputs=inp, outputs=x)
    embeddings = extractor.predict(x_test, batch_size=64, verbose=0)

    pca = PCA(n_components=30, random_state=42)
    emb_pca = pca.fit_transform(embeddings)
    tsne = TSNE(n_components=2, perplexity=35, init="pca", learning_rate="auto", random_state=42)
    emb_2d = tsne.fit_transform(emb_pca)

    pred42 = pd.read_csv(results_root / "runs/cnn_b_seed42/test_predictions.csv")
    tsne_df = pd.DataFrame({
        "sample_index": np.arange(len(y_test)),
        "subject_id": sub_test,
        "y_true": y_test,
        "activity": [ACTIVITIES[i] for i in y_test],
        "y_pred": pred42["y_pred"].to_numpy(),
        "correct": (pred42["y_pred"].to_numpy() == y_test).astype(int),
        "tsne_1": emb_2d[:, 0],
        "tsne_2": emb_2d[:, 1],
    })
    tsne_df.to_csv(output_root / "e5_tsne_coordinates.csv", index=False)
    return conf_df, tsne_df


def generate_academic_figures(results_root="results", output_root="results_academic_v2"):
    """Generate 4 publication-grade presentation figures."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    results_root = Path(results_root)
    output_root = Path(output_root)
    fig_dir = output_root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

    # Fig 1: CNN (9-ch raw) vs Handcrafted 561-feature baselines (Test Accuracy & Macro-F1)
    summary = pd.read_csv(output_root / "e3_test_summary.csv").set_index("model")
    order = ["majority_baseline", "cnn_a", "cnn_b", "cnn_c", "random_forest", "rbf_svm"]
    labels = ["Majority\n(Prior)", "CNN-A\n(9ch Raw)", "CNN-B\n(9ch Raw)", "CNN-C\n(9ch Raw)", "Random Forest\n(561 HCF)", "RBF-SVM\n(561 HCF)"]
    colors = ["#999999", "#6baed6", "#2171b5", "#6baed6", "#fd8d3c", "#d94701"]
    table = summary.loc[order]

    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.8), layout="constrained")
    for ax, col, title in zip(axes, ("test_accuracy", "test_macro_f1"), ("Test Accuracy", "Test Macro-F1")):
        x = np.arange(len(order))
        means = table[f"{col}_mean"].to_numpy()
        stds = table[f"{col}_std"].to_numpy()
        bars = ax.bar(x, means, yerr=stds, capsize=4, color=colors, edgecolor="#333333", linewidth=0.6)
        for bar, m in zip(bars, means):
            txt = f"{m * 100:.2f}%" if col == "test_accuracy" else f"{m:.4f}"
            ax.text(bar.get_x() + bar.get_width() / 2, m + 0.025, txt, ha="center", va="bottom", fontsize=8.5, fontweight="bold")
        ax.set(xticks=x, xticklabels=labels, ylim=(0, 1.12), ylabel=title, title=title)
    fig.suptitle("Protocol 2.0 (E3): 1D CNN (9-ch Raw Signals) vs Classical ML (561 Handcrafted Features) — Test N=2,947")
    fig.savefig(fig_dir / "fig1_cnn_vs_handcrafted.png", dpi=200)
    plt.close(fig)

    # Fig 2: Per-activity Recall comparison — CNN-B vs RBF-SVM vs Random Forest
    p1_cls = pd.read_csv(results_root / "test_class_metrics.csv")
    e3_cls = pd.read_csv(output_root / "e3_class_metrics.csv")
    cls_all = pd.concat([p1_cls[p1_cls.model == "cnn_b"], e3_cls], ignore_index=True)
    short_names = ["Walking", "Upstairs", "Downstairs", "Sitting", "Standing", "Laying"]

    fig, ax = plt.subplots(figsize=(10, 4.8), layout="constrained")
    x = np.arange(6)
    width = 0.26
    for offset, (m_key, m_label, color) in enumerate([
        ("cnn_b", "CNN-B (9ch Raw, 3 seeds)", "#2171b5"),
        ("random_forest", "Random Forest (561 HCF, 3 seeds)", "#fd8d3c"),
        ("rbf_svm", "RBF-SVM (561 HCF)", "#d94701"),
    ]):
        sub = cls_all[cls_all.model == m_key].groupby("activity")["recall"].agg(["mean", "std"]).fillna(0).loc[list(ACTIVITIES)]
        ax.bar(x + (offset - 1) * width, sub["mean"], width=width, yerr=sub["std"], capsize=3, label=m_label, color=color, edgecolor="#333333", linewidth=0.5)
    ax.set(xticks=x, xticklabels=short_names, ylim=(0.65, 1.05), ylabel="Test Recall", title="Per-Activity Test Recall: Where Handcrafted Features Beat 1D CNN (Sitting & Standing)")
    ax.axhline(0.90, linestyle="--", color="gray", alpha=0.5, linewidth=0.9)
    ax.legend(loc="lower right")
    fig.savefig(fig_dir / "fig2_error_comparison_sitting_standing.png", dpi=200)
    plt.close(fig)

    # Fig 3: t-SNE of CNN-B 128-dim GAP embeddings (Panel A: Activities, Panel B: Subject Shift ID 10 vs ID 24)
    tsne_df = pd.read_csv(output_root / "e5_tsne_coordinates.csv")
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.6), layout="constrained")
    act_palette = {
        "WALKING": "#1b9e77",
        "WALKING_UPSTAIRS": "#7570b3",
        "WALKING_DOWNSTAIRS": "#66a61e",
        "SITTING": "#e7298a",
        "STANDING": "#e6ab02",
        "LAYING": "#386cb0",
    }
    for act, label in zip(ACTIVITIES, short_names):
        sub = tsne_df[tsne_df.activity == act]
        axes[0].scatter(sub["tsne_1"], sub["tsne_2"], s=11, alpha=0.68, label=label, color=act_palette[act], edgecolors="none")
    axes[0].set(xlabel="t-SNE 1", ylabel="t-SNE 2", title="(A) Colored by True Activity — Sitting & Standing Overlap")
    axes[0].legend(markerscale=2.0, frameon=True, fontsize=8.5)

    other_sub = tsne_df[~tsne_df.subject_id.isin([10, 24])]
    sub24 = tsne_df[tsne_df.subject_id == 24]
    sub10 = tsne_df[tsne_df.subject_id == 10]
    axes[1].scatter(other_sub["tsne_1"], other_sub["tsne_2"], s=9, alpha=0.22, color="#bdbdbd", label="Other 7 test subjects", edgecolors="none")
    axes[1].scatter(sub24["tsne_1"], sub24["tsne_2"], s=16, alpha=0.80, color="#2171b5", label="Subject ID 24 (99.91% acc)", edgecolors="none")
    axes[1].scatter(sub10["tsne_1"], sub10["tsne_2"], s=18, alpha=0.85, color="#cb181d", label="Subject ID 10 (71.88% acc)", edgecolors="none")
    axes[1].set(xlabel="t-SNE 1", ylabel="t-SNE 2", title="(B) Subject Distribution — Domain Shift on Subject ID 10")
    axes[1].legend(markerscale=1.8, frameon=True, fontsize=8.5)
    fig.suptitle("Protocol 2.0 (E5): CNN-B Learned 128-D Feature Space (GlobalAveragePooling1D, Seed 42, Test N=2,947)")
    fig.savefig(fig_dir / "fig3_cnn_b_tsne_embeddings.png", dpi=200)
    plt.close(fig)

    # Fig 4: Confidence distribution (Correct vs Sitting<->Standing errors) & Reliability Diagram
    pred42 = pd.read_csv(results_root / "runs/cnn_b_seed42/test_predictions.csv")
    probs = pred42[[f"p_{act}" for act in ACTIVITIES]].to_numpy()
    conf = probs.max(axis=1)
    y_true, y_pred = pred42["y_true"].to_numpy(), pred42["y_pred"].to_numpy()
    correct_mask = y_true == y_pred
    ss_mask = ((y_true == SITTING_ID) & (y_pred == STANDING_ID)) | ((y_true == STANDING_ID) & (y_pred == SITTING_ID))
    bins_df = pd.read_csv(output_root / "e5_reliability_bins_seed42.csv")
    conf_sum = pd.read_csv(output_root / "e5_confidence_summary.csv")
    ece42 = conf_sum[conf_sum.seed == 42]["ece_10bins"].iloc[0]

    fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.6), layout="constrained")
    bins_hist = np.linspace(0.3, 1.0, 15)
    axes[0].hist(conf[correct_mask], bins=bins_hist, density=True, alpha=0.65, color="#2171b5", label=f"Correct (n={correct_mask.sum()}, mean={conf[correct_mask].mean():.2f})")
    axes[0].hist(conf[ss_mask], bins=bins_hist, density=True, alpha=0.65, color="#cb181d", label=f"Sit↔Stand errors (n={ss_mask.sum()}, mean={conf[ss_mask].mean():.2f})")
    axes[0].set(xlabel="Max Softmax Probability (Confidence)", ylabel="Density", title="(A) Confidence Distribution: Overconfident Errors")
    axes[0].legend(fontsize=8.5)

    valid_bins = bins_df.dropna(subset=["accuracy", "confidence"])
    centers = (valid_bins["bin_low"] + valid_bins["bin_high"]) / 2
    axes[1].plot([0, 1], [0, 1], linestyle="--", color="gray", label="Perfect calibration")
    axes[1].bar(centers, valid_bins["accuracy"], width=0.08, alpha=0.75, color="#2171b5", edgecolor="#333333", label="Observed accuracy")
    axes[1].set(xlim=(0, 1), ylim=(0, 1), xlabel="Predicted Confidence", ylabel="Observed Accuracy", title=f"(B) Reliability Diagram — CNN-B Seed 42 (ECE = {ece42:.4f})")
    axes[1].legend(loc="upper left", fontsize=8.5)
    fig.suptitle("Protocol 2.0 (E5): Calibration and Prediction Confidence Analysis of Locked CNN-B")
    fig.savefig(fig_dir / "fig4_cnn_b_confidence_calibration.png", dpi=200)
    plt.close(fig)


def run_all(data_root="Dataset/UCI HAR Dataset", results_root="results", output_root="results_academic_v2"):
    """Run complete Protocol 2.0 package (E3, E4a, E5) without touching locked Protocol 1.0 `results/`."""
    results_path = Path(results_root).resolve()
    output_path = Path(output_root).resolve()
    if output_path == results_path or output_path.is_relative_to(results_path):
        raise ValueError("Protocol 2.0 output must be completely separate from locked Protocol 1.0 results/")

    verify_results(results_path)
    summary = run_e3_baselines(data_root, results_path, output_path)
    stats_df = run_e4_statistical_tests(results_path, output_path)
    conf_df, _ = run_e5_embeddings_and_confidence(results_path, output_path)
    generate_academic_figures(results_path, output_path)

    # Write SHA-256 manifest
    manifest_files = {}
    for path in sorted(output_path.rglob("*")):
        if path.is_file() and path.name != "manifest.json":
            manifest_files[path.relative_to(output_path).as_posix()] = file_hash(path)

    write_json(output_path / "manifest.json", {
        "protocol_version": "2.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "protocol_1_lock_sha256": file_hash(results_path / "protocol_lock.json"),
        "protocol_1_untouched": True,
        "files_sha256": manifest_files,
    })

    # Re-verify Protocol 1.0 remained 100% untouched
    verify_results(results_path)
    return summary, stats_df, conf_df


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default="Dataset/UCI HAR Dataset")
    parser.add_argument("--results", default="results")
    parser.add_argument("--output", default="results_academic_v2")
    args = parser.parse_args()
    summary, stats_df, conf_df = run_all(args.data, args.results, args.output)
    print("\n=== E3: Unified Test Comparison ===")
    print(summary.to_string(index=False))
    print("\n=== E4a: Paired Statistical Tests ===")
    print(stats_df.to_string(index=False))
    print("\n=== E5: CNN-B Confidence & ECE ===")
    print(conf_df.to_string(index=False))


if __name__ == "__main__":
    main()
