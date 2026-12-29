"""Rank a fixed-size contact list using pre-call features."""
import json
import sys

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import average_precision_score

CAT = ['job', 'education', 'housing', 'loan', 'poutcome']
NUM = ['previous', 'pdays']


def shortlist(scores, count):
    if not 0 < count <= len(scores):
        raise ValueError('Invalid contact budget')
    return pd.Series(scores).nlargest(count, keep='first').index


def evaluate(df, diagnostics=None):
    frame = df.sample(frac=1, random_state=42).reset_index(drop=True)
    if not frame.y.isin(['yes', 'no']).all():
        raise ValueError('Invalid target')
    y = frame.y.eq('yes')
    split = int(.8 * len(y))
    truth = y.iloc[split:].reset_index(drop=True)
    if truth.nunique() != 2:
        raise ValueError('Holdout must contain both classes')
    budget = len(truth) // 5
    results = dict(records=len(y), holdout=len(truth), budget=budget,
                   subscribers=int(truth.sum()), expected_random=round(budget*truth.mean(), 2))
    for name, model in [('logistic', LogisticRegression(max_iter=500)),
                        ('tree', DecisionTreeClassifier(max_depth=5, min_samples_leaf=100,
                                                        random_state=42))]:
        prep = ColumnTransformer([('categories', OneHotEncoder(handle_unknown='ignore'), CAT),
                                  ('history', StandardScaler(), NUM)])
        pipeline = make_pipeline(prep, model)
        pipeline.fit(frame.iloc[:split][CAT+NUM], y.iloc[:split])
        scores = pipeline.predict_proba(frame.iloc[split:][CAT+NUM])[:, 1]
        if diagnostics is not None:
            # Stable order preserves the same tie rule as shortlist().
            rank = pd.Series(scores).sort_values(ascending=False, kind="stable").index
            cumulative = truth.loc[rank].cumsum().to_numpy()
            diagnostics[name] = [
                dict(contacts=k, captured=int(cumulative[k - 1]))
                for k in sorted({max(1, len(truth) * pct // 100)
                                 for pct in range(5, 101, 5)})
            ]
        selected = truth.loc[shortlist(scores, budget)]
        results[name] = dict(captured=int(selected.sum()),
                             lift=round(selected.mean()/truth.mean(), 3),
                             average_precision=round(float(average_precision_score(truth, scores)),4))
    return results


if __name__ == '__main__':
    print(json.dumps(evaluate(pd.read_csv(sys.argv[1], sep=';')), indent=2))
