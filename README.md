# How fast does the price fall when Binance delists a coin?

<!-- answer -->
- **How fast: 3.8% lower within a tenth of a second, 8.7% within 1 second, 12.6% within 10 seconds, 14.6% within 1 minute.** Measured on the 38 coins Binance removed from its spot market from April 2026 to December 2026 whose post our own detector saw: the lowest price of the typical coin (median) against the last one before the post.
- **There is usually a warning:** 51 of the 53 coins removed in the last twelve months had carried Binance's monitoring tag before.
- **Time to act:** trading typically ends 14 days after the post (13 posts). The post names the day.
<!-- /answer -->

![How far the typical price has fallen, from the post to one minute after it](chart.svg)

Most tables of delistings start with an hourly or a daily candle. This one starts a tenth of a second after our detector saw Binance's post. Renewed every day.

## The price after each moment

<!-- numbers -->
The 38 spot coins whose post our own detector saw:

| After our detector saw the post | Lowest price until then | Where the price stood at that moment |
|---|---|---|
| 0.1 second | 3.8% lower | 3.7% lower |
| 1 second | 8.7% lower | 8.2% lower |
| 10 seconds | 12.6% lower | 9.3% lower |
| 1 minute | 14.6% lower | 11.0% lower |

All 86 coins of Binance's delisting posts from 2025-12-31 to 2026-12-31, contracts on Binance futures included: 10.7% lower within 1 minute.
<!-- /numbers -->

"Lowest price until then" is a price somebody sold at, not one everybody could get. The right-hand column is where the price stood at that moment: some coins recover a part of the first fall. [The same question on our site, with the biggest falls](https://ticklisting.com/answers/binance-delisting-price/)

## The 15 latest delisted coins

<!-- delistings -->
| Coin | Announced (UTC) | Within 0.1 second | 1 second | 10 seconds | 1 minute | Monitoring tag before | Last day of trading |
|---|---|---|---|---|---|---|---|
| PNUT | 2026-12-15 17:13:04.803 | 3.2% lower | 4.9% lower | 4.9% lower | 7.6% lower | no | 2026-12-16 |
| GLMR | 2026-12-08 03:00:12.863 | 0.4% lower | 0.4% lower | 0.4% lower | 0.8% lower | since 2026-08-11 | 2026-12-22 |
| GNS | 2026-12-08 03:00:12.863 | 0.4% lower | 0.4% lower | 0.4% lower | 0.4% lower | since 2026-09-04 | 2026-12-22 |
| HEI | 2026-12-08 03:00:12.863 | 9.6% lower | 9.6% lower | 11.7% lower | 12.9% lower | since 2026-05-22 | 2026-12-22 |
| MOVR | 2026-12-08 03:00:12.863 | 9.0% lower | 11.2% lower | 12.4% lower | 20.8% lower | since 2026-08-11 | 2026-12-22 |
| EPIC | 2026-10-14 06:00:11.292 | 9.5% lower | 11.7% lower | 11.8% lower | 11.8% lower | since 2026-05-22 | 2026-10-28 |
| QUICK | 2026-10-14 06:00:11.292 | not lower | not lower | not lower | 5.0% lower | since 2026-04-30 | 2026-10-28 |
| ICX | 2026-08-20 06:00:08.885 | 11.4% lower | 11.6% lower | 12.7% lower | 12.7% lower | since 2026-08-11 | 2026-09-03 |
| SCRT | 2026-08-20 06:00:08.885 | 12.1% lower | 13.8% lower | 14.2% lower | 14.2% lower | since 2026-07-03 | 2026-09-03 |
| STORJ | 2026-08-20 06:00:08.885 | 5.1% lower | 7.8% lower | 11.3% lower | 11.3% lower | since 2026-05-22 | 2026-09-03 |
| ACX | 2026-08-03 03:30:13.993 | 2.6% lower | 6.7% lower | 16.7% lower | 16.7% lower | since 2026-07-24 | 2026-08-17 |
| HFT | 2026-08-03 03:30:13.993 | 14.0% lower | 14.9% lower | 14.9% lower | 14.9% lower | since 2026-05-22 | 2026-08-17 |
| PIVX | 2026-08-03 03:30:13.993 | not lower | not lower | 1.5% lower | 3.4% lower | since 2026-06-18 | 2026-08-17 |
| PYR | 2026-08-03 03:30:13.993 | 1.4% lower | 1.4% lower | 2.9% lower | 4.3% lower | since 2026-07-03 | 2026-08-17 |
| VANRY | 2026-08-03 03:30:13.993 | 2.5% lower | 5.0% lower | 6.8% lower | 7.9% lower | since 2026-07-03 | 2026-08-17 |
<!-- /delistings -->

The lowest price within that time, against the last one before the post.

## What happens to coins I hold?

They stay yours. Binance's post names the last day of trading and a later day until which the coin can be withdrawn; in its posts of 2026 that was about two months more. Read both days in the post itself: they differ from coin to coin.
[What to do with a coin that is being delisted](https://ticklisting.com/answers/what-happens-to-coins-when-binance-delists/)

## How do I hear of it?

Binance publishes its delistings in its [announcements](https://www.binance.com/en/support/announcement/delisting?c=161&navId=161). [A free alert in Telegram for every delisting](https://ticklisting.com/binance-delisting-alert/) spares you the case where you hear of it hours later; it does not beat the first seconds in the table.

## The file

[`data/binance-delistings.csv`](data/binance-delistings.csv): twelve months, one row per coin, spot and futures.

| Column | Meaning |
|---|---|
| `post_id` | the post; a post that names four coins has four rows |
| `market` | what Binance ends: `spot` or `futures` |
| `coin` | the ticker |
| `announced_at` | when the post came out, UTC |
| `lowest_100ms_pct` … `lowest_24h_pct` | the lowest price within 0.1, 1 and 10 seconds, 1 and 5 minutes, 1 hour and 24 hours, against the last one before the post, in %; negative = lower |
| `change_100ms_pct` … `change_24h_pct` | where the price stood at the end of that time |
| `monitoring_tag`, `tagged_on` | whether the coin had carried Binance's monitoring tag before, and since when; spot only |
| `last_trading_day` | the day the post names in its headline |
| `official_url`, `page_url` | Binance's own post, and the page with the chart |

```python
import pandas as pd
d = pd.read_csv("data/binance-delistings.csv")
seen = d[(d.market == "spot") & d.lowest_1s_pct.notna()]
print(seen[["lowest_100ms_pct", "lowest_1s_pct", "lowest_10s_pct", "lowest_1m_pct"]].median())
```

To renew this copy: `python3 update.py`, no key and no packages needed.

## Known limits

- The first ten seconds are known only for posts our own detector saw, since April 2026. The time of older posts comes from elsewhere and can lie some seconds before anybody could read them, so those fields are empty.
- The seconds come from Binance's public single trades, the minute from one-second prices of the same market.
- The figures at the top all stand on the same coins. The file also holds the coins that Binance ended on futures alone.
- Coins are given by ticker. Binance is not involved in this list. Past moves promise nothing; this is information, not advice.

Kept by [TickListing](https://ticklisting.com), which detects exchange listings and delistings. The text was written with AI; the numbers are worked out from public trades.

The figures and the file: free for your own work and research, not for commercial use. Please name TickListing and link to our site. The prices behind them are public market data of Binance and others.
