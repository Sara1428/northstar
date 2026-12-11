# Dataset notes

The default local dataset is synthetic, generated deterministically by `northstar/data/generate.py`. It contains 3,000 customer rows, 120 product rows and 12,000 order rows. A known West-region deterioration is planted in the final 45 days to permit repeatable testing. Ground truth is stored separately in `data/generated/ground_truth.csv` and must never be provided to the agents during benchmark runs.

For a real-data extension, download the Olist Brazilian E-Commerce Public Dataset from https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce. Its published license is CC BY-NC-SA 4.0. Verify current terms and cite Olist before reuse. Map orders, customers, order items and products into NORTHSTAR's schema; derive order value from item prices and freight, and delivery duration from purchase and delivered timestamps. Real data does not contain NORTHSTAR's planted incident labels.
