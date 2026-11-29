# Insights

## Insights

- 2026-10-31: Distance is signed, `D = sqrt(0.5 * (1 - rho))` on Spearman correlation, so negatively correlated ETFs count as far apart. `VOO` and `VEA` are required anchors in every selection method.
- 2026-08-10: `fillna(median)` before covariance (max-div selection, `correlate_utils`, HRP) shrinks covariance, inflates diversification ratios and understates volatility.
- 2026-10-31: The liquidity screen ranks by volume summed over 2020-2025 (top 500), not one anchor year, so one regime does not dominate. The export keeps all 500; the start-date (full-history) filter runs later, in the selection stage.

## Tested ideas

- 2026-06-18: The return-vol screen keeps ETFs with >= 5 usable years, judged over full usable history, weekly max drawdown no worse than -15% and average yearly return >= 3%, ranked by weekly volatility. It replaced a min-yearly-return / bad-year rule after several 2026-06-17 variants (including a latest-five-years window, reverted).

## Untried ideas

- 2026-10-31: Covariance shrinkage (Ledoit-Wolf) for the allocators. Promising because max-Sharpe and max-div are sensitive to the noisy sample covariance; cost is small (one estimator swap plus a test).
