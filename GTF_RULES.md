# GTF Notes — Get Together Finance ("Trading Beyond Ordinary")

> Transcribed from the user's personal course PDF `562885610-GTF-notes.pdf`
> (© Get Together Finance 2021). The source PDF is scanned/image-based (no
> text layer), so this file was produced by rendering each of the 62 pages
> to an image and transcribing them by hand, page by page, to avoid missing
> anything. Diagrams are described in words where a picture can't be
> reproduced in markdown. This is the primary rulebook `check-stock-alert`
> uses to judge scanner alerts.

---

## Topics covered in this course

- Formation of the candles
- What is Demand & Supply
- Types of the zone
- Strength of the zone & pattern of the zone
- Zone Marking
- Trade Setup
- Chart language
- Market Psychology
- Trend Analysis
- Trading on different time frames
- How to look on chart for overall bigger picture
- Trade Score
- Different ways of entry
- Credibility of zone
- Risk Management
- Moving average & their correlation
- Advance trend analysis
- Trading against the trend (Always 2 step ahead)
- Conventional theory of candlestick formation & how to use this with demand & supply
- Gap Theory
- How to merge multiple level
- Market Traps
- Support Resistance V/S Demand & Supply
- Conventional Patterns V/S Demand & Supply
- Sectorial Analysis
- Conventional Indicators
- Stock scanning with top down approach
- Stoploss Trailing
- Putting it all together (Transformation Completed)

---

## 1. Fundamentals of Candle Formation

**Structure of the candle**: Open, Close, Upper wick, Lower wick, Body.

- **Green Candle**: candle closes higher than its opening price.
- **Red Candle**: candle closes lower than its opening price.

### Type of candles — Exciting Candle Formation

1. When the body part of the overall candle is **more than 50%** of its
   total range, the candle is known as an **Exciting Candle**. The body
   part of the candle denotes the strength of the overall candle.
2. A candle with just-over-50%-body is a **Green/Red Exciting Candle**.
3. A candle with an even higher body proportion (very little wick) is a
   **Green/Red Exciting Strong Candle** (also called "Explosive Candle") —
   same structure as an Exciting Candle but with higher body % = higher
   strength.

### Base Candle Formation

When the body of the overall candle is **less than 50%**, the candle is
known as a **Base Candle** — meaning the number of buyers is almost equal
to the number of sellers.

- Base type 1: Buyers marginally higher than Sellers, e.g. 80,000 Buyers /
  60,000 Sellers.
- Base type 2: Buyers marginally higher than Sellers, e.g. 80,000 Buyers /
  72,000 Sellers (closer to equal than type 1).
- Base type 3: Buyers marginally **lower** than Sellers, e.g. 60,000 Buyers
  / 80,000 Sellers.
- Base type 4: Very small movement, denotes an almost equal number of
  Buyers and Sellers (doji-like, minimal body, wicks both sides).

Candle formation summary: Green Exciting Candle (Normal) → Green Exciting
Candle (Strong) → Red Exciting Candle (Normal) → Red Exciting Candle
(Strong), and separately the 4 base-candle shapes above (all shown as small
or cross-shaped bodies with wicks).

### Strength of Candles — Demand Zone (buying side)

Sequence read left→right as: [Red candle] [Base candle] [Green candle].
Three grades, increasing strength (bigger green legout candle relative to
the base/legin):
- **Normal Buying**
- **Strong Buying**
- **Very Strong Buying**

### Strength of Candles — Supply Zone (selling side)

Sequence read left→right as: [Green candle] [Base candle] [Red candle].
Three grades, increasing strength (bigger red legout candle relative to the
base/legin):
- **Normal Selling**
- **Strong Selling**
- **Very Strong Selling**

---

## 2. Pattern of a Zone

Four canonical patterns, each named Leg-in → Base → Leg-out:

1. **DBR — Drop Base Rally** (REVERSAL pattern): a drop (red) candle, then a
   base, then a rally (green) candle. Creates a **Demand Zone (D.Z.)**
   marked at the base.
2. **RBR — Rally Base Rally** (CONTINUOUS pattern): a rally (green) candle,
   then a base, then another rally (green) candle. Also creates a
   **Demand Zone (D.Z.)** marked at the base.
3. **RBD — Rally Base Drop** (REVERSAL pattern): a rally (green) candle,
   then a base, then a drop (red) candle. Creates a **Supply Zone (S.Z.)**
   marked at the base.
4. **DBD — Drop Base Drop** (CONTINUOUS pattern): a drop (red) candle, then
   a base, then another drop (red) candle. Also creates a **Supply Zone
   (S.Z.)** marked at the base.

So: reversal patterns have legin and legout of *different* colors; continuous
patterns have legin and legout of the *same* color. Red→Base→Green and
Green→Base→Green both make Demand zones (buying interest); Green→Base→Red
and Red→Base→Red both make Supply zones (selling interest). This matches
`detect_zones()` in `scanner.py` (DBR/RBR → demand, RBD/DBD → supply).

---

## 3. Zone Marking

### Demand Zone (DZ)

While marking the Demand Zone: the **Body (Higher)** of all base candles and
the **Lower Wick** of all base candles are considered.

- Line marked at the **Body (Higher)** of the base = **Proximal Line**.
- Line marked at the **Wick (Lower)** of the base = **Distal Line**.

The area between Proximal and Distal is the "Demand Zone area of pending
orders." The green exciting (legout) candle forms right after the base,
breaking up out of this zone.

### Supply Zone (SZ)

While marking the Supply Zone: the **Body (Lower)** of all base candles and
the **Higher Wick** of all base candles are considered.

- Line marked at the **Body (Lower)** of the base = **Proximal Line**.
- Line marked at the **Wick (Higher)** of the base = **Distal Line**.

The area between Proximal and Distal is the "Supply Zone area of pending
orders." The red exciting (legout) candle forms right after the base,
breaking down out of this zone.

### Steps of Marking Zones (identification & marking of Demand Zone)

1. Mark a horizontal line at the current market price.
2. Look left & down for an explosive upmove (green exciting candle).
3. Mark legin, base, legout.

Two ways of marking (a Proximal/Distal table):

| | Body to Wick | Wick to Wick |
|---|---|---|
| **Proximal Line** | Highest body of all base | Highest wick of all base |
| **Distal Line** | Lowest wick of all base | Lowest wick of all base |

Note: "Initially we will focus on **Body to Wick**" — i.e. the course's
default/primary zone-marking convention is Body-to-Wick, matching the
scanner's own default (`scanner.py` DOCS.md §3 uses body-to-wick marking).

### Identification & Marking of Supply Zone

1. Mark a horizontal line at the current market price.
2. Look left & up for an explosive drop (red exciting candle).
3. Mark legin, base, legout.

Two ways of marking (Supply Zone Proximal/Distal table):

| | Body to Wick | Wick to Wick |
|---|---|---|
| **Proximal Line** | Lowest body of all base | Highest wick of all base |
| **Distal Line** | Highest wick of all base | Lowest wick of all base |

### Important point

- In a demand zone, legout will be **green**; in a supply zone, legout will
  be **red**.
- Legin may be either green or red, depending on the pattern (see DBR/RBR/
  RBD/DBD above).

### Booster point

Legout should be **explosive**, so we can say there's enough pending order
at the base and our zone is powerful.

---

## 4. Trade Setup

After marking a demand zone or a supply zone, the trade setup is marked as
follows:

### ENTRY

1. After marking the Demand Zone, entry point is marked **just above the
   proximal line**.
2. After marking the Supply Zone, entry point is marked **just below the
   proximal line**.

### STOP LOSS

Stop Loss should be **just below the distal line** of the demand zone, and
**just above the distal line** of the supply zone.

### TARGET

Target is marked equivalent to **double the difference between Entry point
and Stop Loss (2:1 reward:risk)** — and the trade setup should actually
permit this (i.e. there should be room to the next opposing zone).

Example: Entry `125`, Stop Loss `120` (risk = Rs.5), Target = `135`
(2× the Rs.5 risk above entry). This matches `TARGET_RR_MULTIPLE: '2.0'` in
the scanner's `scan.yml` — the scanner's default is exactly the GTF 2:1 rule.

---

## 5. Exceptional Zone Marking

For **reversal patterns** (DBR / RBD) specifically, there's an exceptional
marking variant used when the legin candle (or legout candle) itself should
extend the zone boundary:

- **DBR exceptional marking (legin)**: Distal Line = lowest wick of the
  **legin**, not just the base — used when the legin's wick extends lower
  than the base's wick.
- **DBR exceptional marking (legout)**: Distal Line = lowest wick of the
  **legout**.
- **RBR exceptional marking (legout)** (continuous pattern): Distal Line =
  lowest wick of the legout.
- **RBD exceptional marking (legin)**: Distal Line = highest wick of the
  **legin**.
- **RBD exceptional marking (legout)**: Distal Line = highest wick of the
  **legout**.
- **DBD exceptional marking (legin / legout)** (continuous pattern): Distal
  Line = highest wick of the legin/legout as applicable.

In short: normally Distal Line comes only from the base candles, but if the
legin or legout candle's wick is *more extreme* than any base wick, extend
the Distal Line to that legin/legout wick instead — the zone should always
cover the true full range of the move.

---

## 6. Candle Break Down & Market Psychology

- A **zone with fewer base candles is a strong zone**.
- A **zone with multiple base candles is a weaker/less strong zone** (more
  time spent basing = more of the original pending-order imbalance has
  likely already been absorbed).

**Note**: Use zones with the minimum number of base candles. If you must
consider a multi-base-candle zone, make sure it has a strong legout candle
to compensate.

---

## 7. Price Origin and Closing Concepts

### Price Origin

The **origin of the move** is the base immediately preceding the
legout — this is the zone itself. When price returns to hit this zone:
- If it hits with **normal selling/buying pressure**, expect a normal
  reaction off the zone.
- If it hits with **more selling/buying pressure** (i.e. multiple candles
  building up momentum into the zone), the reaction may be stronger.

### Closing Concepts

- **Demand Zone (DZ)**: the **legout candle should close ABOVE the legin**
  candle. If the legout candle's close does *not* clear above the legin,
  the zone marking is invalid (✗).
- **Supply Zone (SZ)**: the **legout candle should close BELOW the legin**
  candle. If not, invalid (✗).

This is a validity check on top of the legin/base/legout pattern — the
legout must actually close beyond the legin's body, not just poke through
with a wick.

### Another formation of exciting candle (gap-based)

- A **significant gap + base candle = Exciting Candle**, even if the base
  candle's own body is small. I.e. a candle that gaps up/down away from the
  prior candle, followed immediately by a base, can substitute for a
  "normal" exciting legin/legout — the gap itself supplies the excitement.
  This matches the scanner's `GAP_LEGOUT_PCT` config (gap-legout rule
  bypasses the normal body% threshold).
- The same "if price hits the zone with normal vs. more selling/buying
  pressure" reaction logic applies to gap-based zones too.

---

## 8. Distribution of Buying/Selling (multi-leg origin)

- **Closing above = selling pressure absorbed**: a sequence of several
  small green candles climbing step-by-step (each closing above the last)
  that originates from a base — the **origin of the move** is the base at
  the start of that climbing sequence, not any of the intermediate candles.
- **Closing below = buying pressure absorbed**: the mirror case on the way
  down — a sequence of red candles each closing below the last, originating
  from a base at the top.

This generalizes the legin/base/legout pattern to multi-candle "staircase"
moves: the true origin/zone is still the base at the start of the whole
directional sequence, even if the move itself takes several candles to
fully develop.

---

## 9. Trend Analysis

### Why trend matters

Zones tell you whether to be a buyer or a seller (location). **Trend tells
you whether to actually take that signal** — i.e. whether to go long in a
demand zone or short in a supply zone.

- You should be a **buyer at demand if the stock is in an Uptrend**.
- You should be a **seller at supply if the stock is in a Downtrend**.

### How to read trend (the "clock" method)

1. Add a **50 SMA** to the price chart.
2. From the current candle, count **7 days (candles) backwards**.
3. Draw a vertical line on the 7th candle back.
4. Where that vertical line intersects the 50 SMA, draw a horizontal line.
5. Picture a clock face with positions **12, 3, 6** on it.

**The Rule:**
1. If the moving average is trading **between 12 and 3 o'clock** and the
   MA's color is **green**, trend is **UP**.
2. If the moving average is trading **between 3 and 6 o'clock** and the
   MA's color is **red**, trend is **DOWN**.
3. If the moving average is trading **close to 3 o'clock** (regardless of
   red/green color), trend is **Sideways**.

This is a slope-based read of the 50 SMA over a 7-bar lookback — directly
analogous to `compute_trend()` in `scanner.py` (DOCS.md §5), which computes
the SMA50 slope over the same 7-bar window and thresholds at ±0.05%. The
scanner's `Up`/`Down`/`Side` trend output IS this GTF trend read, computed
numerically instead of by eye.

**Caution**: Buying at demand when the stock is in a downtrend, or selling
at supply when the stock is in an uptrend, **can be extremely dangerous**.

---

## 10. Trading on Different Time Frames

Three roles per trading style — Higher Time Frame (HTF, "location" — where
zones are marked), Intermediate Time Frame (ITF, "trending" — where trend
is read), Lower Time Frame (LTF, "execution" — where the actual entry is
taken):

| Trading purpose | HTF (location) | ITF (trending) | LTF (execution) |
|---|---|---|---|
| Hourly income | 75 min | 15 min | 5 min / 3 min |
| Daily income | Daily chart | 75 min | 15 min / 10 min |
| Weekly income | Weekly chart | Daily chart | 125 min / 75 min |
| Monthly income | Monthly chart | Weekly chart | Daily chart |

This maps directly onto the scanner's own multi-timeframe structure
(`TIMEFRAMES: '1wk,1d,125m'` in `scan.yml`, with `trend_tf_for()` /
`zone_tf_for()` in `scanner.py` picking the next HTF up) — the scanner is
essentially running the "Weekly income" row: Weekly = location, Daily =
trend, 125m = execution.

### Curve Analysis (a.k.a. Location Analysis)

"Location" = how high or how low price currently sits within the price
curve between the nearest supply and nearest demand zone.

**Caution:**
1. If buying on a strong daily demand but price is near a **weekly supply**,
   the trade is very likely to get stopped out.
2. If selling on a strong 15-min supply but price is near a **daily
   demand**, the trade is very likely to get stopped out.

(I.e. always check the next-higher timeframe's opposing zone before taking
a lower-timeframe signal — this is effectively the same idea as the
scanner's HTF confluence / "30% rule" filter, DOCS.md §6.)

### Steps in identifying location on a price chart

1. Mark the nearest fresh supply zone & nearest fresh demand zone.
2. Divide the area between supply and demand into **3 parts** using a
   retracement/Fibonacci-style tool, starting from the supply zone's
   proximal line down to the demand zone's proximal line.

This produces 5 labeled bands from top to bottom:
`S.Z` → **Very High on the curve** → **High on the curve** → *(retracement
tool / Equilibrium line)* → **Low on the curve** → **Very Low on the curve**
→ `D.Z`.

### Rules (curve-based action)

1. If CMP (current market price) is trading **High** or **Very High** on
   the curve → **Action: SELL** (at the execution timeframe).
2. If CMP is trading **Low** or **Very Low** on the curve → **Action: BUY**
   (at the execution timeframe).
3. If CMP is trading in the **Equilibrium** area → go to the trending
   (intermediate) timeframe, check the trend, and plan the trade according
   to the trend.

### At the Intermediate Time Frame (when price is in equilibrium)

- Trend Up → **BUY**
- Trend Down → **SELL**
- Trend Sideways → **IGNORE**

**Note:**
1. If there's no fresh supply but there IS fresh demand — assume the stock
   is trading in equilibrium and trade with the trend.
2. If there's no fresh demand but there IS fresh supply — assume the stock
   is trading in equilibrium and trade with the trend.

---

## 11. Trade Score

Three components, each scored, summed into a total "Trade Score":

### Freshness
| | | Score |
|---|---|---|
| a. | If level is fresh | **3** |
| b. | If level is tested once | **1.5** |
| c. | If level is tested twice | **0** |

### Strength
| | | Score |
|---|---|---|
| a. | If price leaves the level with a gap | **2** |
| b. | If price leaves the level with 2 exciting candles | **2** |
| c. | If price leaves the level with only one exciting candle and no gap | **1** |

### Time at the Base
| | | Score |
|---|---|---|
| a. | If we have 1–3 boring (base) candles | **2** |
| b. | If we have 4–5 boring (base) candles | **1** |
| c. | If we have more than 5 boring candles | **0** |

**Max total = 3 + 2 + 2 = 7.** This is *exactly* the scanner's own zone
scoring formula (`scanner.py` DOCS.md §4: Freshness 0–3 + Strength 0–2 +
Time-at-Base 0–2 = max 7.0) — the scanner's `Score` field on every alert
email **is** this GTF Trade Score, computed automatically. So when
`check-stock-alert` reads `Score: 7.0` off an alert email, that number
already IS the GTF trade score — no separate recomputation needed, just
apply the note below.

**Note (governs which Entry Type to use):**
- If trade score is **7** → take **Entry type 1**.
- If trade score is **5–6** → take **Entry type 2 / 3**.
- **No trade should be taken below a score of 5.**

---

## 12. Different Types of Entry & Credibility

### Entry type 1 (Score 7 — "Set & Forget Trade")

Used only when Trade Score = 7. Entry is kept **just above the proximal
line** (for demand) immediately — no extra confirmation candle needed,
because a 7-score zone is already maximally fresh/strong/tight.

### Entry type 2 (Trade Score ~6)

Used when the zone isn't a clean 7. Requires the price to **wait until a
candle closes inside the zone**, and the **next candle should also open
within the same zone**, before treating the entry line as valid:
- 1st candle should **close within** the zone.
- 2nd candle should **open within** the zone.

### Entry type 3 — "Confirm Entry"

The most conservative: requires **two full confirming candles**:
- 1st candle should **close within** the zone.
- 2nd candle should **leave the zone** on the correct side (upside for
  demand, downside for supply).

Only once that 2nd candle clears the zone is the entry line considered
active.

### Credibility of a Zone

**Case 1 — Reaction zones are not reliable.** If a zone (e.g. Demand Zone
2) was itself formed purely as a *reaction* to a nearby prior zone (e.g. an
adjacent Supply Zone, or a first Demand Zone 1 very close by), that second
zone is **non-reliable / not tradable** — its legout candle was driven by
the nearby opposing zone rather than by independent fresh buying/selling
interest. Always check whether a candidate zone's formation was "caused"
by a neighboring zone before trusting it.

**Case 2 — Reliable because of good closing.** Even a zone that formed close
to / off the back of a prior zone CAN still be tradable if its legout
candle shows good closing (closes convincingly beyond the legin, strong
body) — good closing strength overrides the "too close to prior zone"
concern.

**Case 3 — Reliable zone.** A second zone (D.Z 2) that formed at a clear,
independent distance from the first (D.Z 1), with its own clean legin/base/
legout, is reliable.

**Case 4 — Non-reliable zone.** A second zone (D.Z 2) sitting right at/near
the edge of a first zone (D.Z 1), without independent distance or a
strong legout, is non-reliable.

The general principle across all four cases: **proximity to a prior zone
alone doesn't disqualify a zone — weak/ambiguous closing does.** A close
zone with a strong, decisive legout candle is still tradable; a close zone
with a weak/ambiguous legout is not.

---

## 13. Risk Management

**Formula**: `Qty = risk per trade / (entry − stop loss)`

Example base case: **₹1 Lakh capital → ₹1,000 risk per trade** (1% risk).

**Risk per trade guideline by experience level:**
- **1%** — Beginners
- **1.50%** — Intermediate
- **2%** — Pro Trader

**Reference table — 10 trades/month, at different R:R and risk %:**

| R:R | Risk % | 5 Target/5 SL | 6 Target/4 SL | 7 Target/3 SL |
|---|---|---|---|---|
| 2:1 | 1% | 10K/5K → **5K net P&L** | 10K/5K → **8K net P&L** | 10K/5K → **11K net P&L** |
| 2:1 | 2% | 20K/10K → **10K net P&L** | 24K/8K → **16K net P&L** | 28K/6K → **22K net P&L** |
| 3:1 | 1% | 15K/5K → **10K net P&L** | 18K/4K → **14K net P&L** | 21K/3K → **18K net P&L** |

(Columns read as: out of 10 trades/month, N hit target vs (10−N) hit stop
loss, and the resulting net P&L in ₹ thousands.) Takeaway: a **higher win
rate at the same R:R** (moving from 5/5 to 7/3 split) meaningfully compounds
net P&L — reinforcing why Trade Score / Entry Type filtering (§11–12)
matters, since higher-quality setups are what push the win rate from 5/5
toward 7/3.

---

## 14. Moving Averages & Their Correlation

Two types: **Simple Moving Average (SMA)** and **Exponential Moving
Average (EMA)**.

- **SMA**: price has equal weightage. Rolling average recalculated each bar,
  e.g. `100+100+100+100+100=500/5=100`, next bar drops the oldest and adds
  the newest: `...+105=505/5=101`, `...+110=515/5=103`, etc. — a straight
  rolling mean.

### Application of EMA

- **Golden Cross over**: if a **lower-period MA cuts a higher-period MA to
  the upside**, it's called a Golden Crossover. (Bullish signal.)
- **Death Cross over**: if a **lower-period MA cuts a higher-period MA to
  the downside**, it's called a Death Crossover. (Bearish signal.)

### Important points

1. Moving averages work properly **only in a trending market**.
2. We still look for the zone setup as usual — the EMA is only used as an
   **added trade score** factor, not a standalone signal.
3. If a moving average (20 EMA or 50 EMA) is running **through the zone**
   itself, that gives an **additional trade score of +1**.
4. Moving averages should be applied **only on the execution timeframe**
   (LTF).
5. **Golden Crossover → supports a Demand zone (bullish).**
6. **Death Crossover → supports a Supply zone (bearish).**

---

## 15. Advanced Trend Analysis

Trend isn't just "up" or "down" from the 50-SMA read (§9) — it can be
refined by counting how many **opposing zones get breached** as price
moves:

- **If ONE demand zone is breached** (price closes through/below a demand
  zone) while trend was up → **trend becomes Sideways**.
- **If TWO demand zones are breached** → **trend flips to Down**.
- **If ONE supply zone is breached** (price closes through/above a supply
  zone) while trend was down → **trend becomes Sideways**.
- **If TWO supply zones are breached** → **trend flips Up**.

This gives a more mechanical, zone-based way to track trend transitions
than eyeballing the SMA slope alone — each opposing-zone breach is a step
down in trend conviction (Up → Sideways → Down), and it takes clearing two
zones (not just one) to fully flip trend direction.

---

## 16. Confirmation Entry — Trading Against the Trend / Single-Timeframe Trading

Addresses two related questions: **how to trade on a single timeframe**,
and **how to trade against the (higher-timeframe) trend** safely.

**Case 1**: If price is approaching a big-timeframe (e.g. weekly) demand
zone with selling pressure, **wait for it to breach one supply zone on the
daily timeframe first** (confirmation that daily-timeframe sentiment has
flipped) before buying. Then **buy when price comes back again into that
big-timeframe demand zone.**

**Case 2**: If, on the way down into the big-timeframe demand zone, a daily
supply zone gets breached AND price forms a small demand zone right at/
near the big-timeframe zone's edge, that small daily demand zone can also
be considered a valid area to go long (it's confirmation forming right at
the level you wanted anyway).

**Case 3 — if price arrives without ever forming a clean daily supply zone
to breach**: for the safer side, **combine multiple small demand zones
(e.g. DZ 1 & DZ 2) that formed on the daily timeframe** near the big
timeframe zone, and treat the combined area as the long entry zone.

The general idea: don't blindly buy a big-timeframe demand zone the first
time price touches it if you're trading against a lower-timeframe
downtrend — wait for the lower timeframe to show its own reversal
confirmation (a breached opposing zone, or a fresh same-side zone) before
committing.

---

## 17. Candlestick Patterns (Conventional Theory) vs. Demand & Supply

The course covers standard candlestick reversal patterns and how they
relate to/reinforce the zone (demand/supply) framework:

### Bullish Harami (signifies UP move)
First candle red, second candle green. The second (green) candle's body
must be **within the range of the first candle's body**, and its wick
within the first candle's wick range (i.e. the green candle is "contained"
inside the prior red candle).

### Bearish Harami (signifies DOWN move)
Mirror: first candle green, second candle red, with the red candle's body/
wick contained within the green candle's body/wick range.

### Bullish Engulfing (signifies UP move)
First candle red, second candle green, and this time it's reversed: the
**first (red) candle's body is within the range of the second (green)
candle's body** and wick within wick — i.e. the green candle "engulfs"/
encompasses the prior red candle.

### Bearish Engulfing (signifies DOWN move)
Mirror: first candle green, second candle red, with the red candle
engulfing the green candle's body and wick range.

### Morning Star (signifies UP move)
Three candles: red, then a small base/doji candle, then a green candle.
The **green candle should close above the half-point of the red candle's
body**. For a safer/stronger read, require the green candle to close above
the **entire range** of the red candle — this is effectively a strong DBR
(Drop-Base-Rally) structure.

### Evening Star (signifies DOWN move)
Mirror: green, small base/doji, then red. The **red candle should close
below the half-point of the green candle's body**; for safety require it to
close below the entire range of the green candle — a strong RBD structure.

### Hammer (Bullish pattern)
Small body near the top of the candle's range with a long lower wick
(Close/Open near High, Low far below). A **Green Hammer takes priority**
over a Red Hammer (both signify a bullish reaction, but green is the
stronger read) — the long lower wick shows rejection of lower prices.

### Inverted Hammer (Bearish pattern)
Small body near the bottom of the range with a long upper wick (Open/Close
near Low, High far above). A **Red Inverted Hammer takes priority**.
Signifies a down move — rejection of higher prices.

### Shooting Star
Defined as **a Hammer appearing at the end of a downtrend, OR an Inverted
Hammer appearing at the end of an uptrend**:
1. A green Hammer-shaped candle at the bottom of a downtrend sequence marks
   the **Demand Zone (D.Z)** — the reversal point.
2. A red Inverted-Hammer-shaped candle at the top of an uptrend sequence
   marks the **Supply Zone (S.Z)** — the reversal point.

The throughline for this whole section: conventional candlestick patterns
aren't a competing system — they're additional confirmation that lines up
with (and can help spot) the same legin/base/legout zone structure the
course already teaches. A Morning Star **is** a strong DBR; a Shooting
Star **is** a legin/legout pair marking a zone.

---

## 18. Gap Theory

### Real Gaps
The market truly closed and later truly re-opened, producing a genuine
difference between previous-day close and next-day open. Commodity markets
are especially prone to **rollover gaps**.

### Fake Gaps
Generally occur as a result of mathematical calculation. These occur only
in **global markets** and do **not** occur in Indian markets.

### Inside Gap
If a gap occurs **within the range of the previous candle**, it is called
an Inside Gap — i.e. the next candle opens with a gap, but that open still
falls inside the prior candle's High–Low range.

### Outside Gap
If a gap occurs **outside the range of the previous candle**, it is called
an Outside Gap — the next candle opens beyond the prior candle's full
High–Low range.

### Novice Gap
A gap **in the same direction as the trend** is called a Novice Gap (e.g. a
gap-up candle inside an existing uptrend, or a gap-down candle inside an
existing downtrend — direction of gap matches direction of the prevailing
trend).

### Pro Gap
A gap **in the opposite direction of the trend** is called a Pro Gap (e.g.
a gap-down candle appearing inside an uptrend, or a gap-up candle appearing
inside a downtrend — the gap goes against the prevailing trend).

### Application of Gaps (Novice & Pro Gap) — these boost trade probability

1. **APP 1**: A **Novice Gap into the zone** (i.e. a novice-gap candle is
   part of forming the demand/supply zone itself) makes that particular
   trade a **high-probability trade**.
2. **APP 2**: A **Novice Gap into a Pro Gap** (the zone itself was formed
   with a Pro Gap, and price later approaches it with a Novice Gap) makes
   that trade a **high-probability trade**.
3. **APP 3**: A **Pro Gap away FROM the zone** (the legout/departure from
   the zone happened on a Pro Gap) makes that trade a **high-probability
   trade**.

(Read together: gaps that show conviction — either forming the zone with a
gap, or leaving the zone with a gap against the recent grain, or arriving
back at a zone with a same-direction gap — all raise trade quality above
the baseline legin/base/legout read.)

### Another Important Gap

- **Significant Gap**: a gap that occurs beyond the range of the previous
  candle is called a Significant Gap (same concept as Outside Gap, named
  again in this context).
- **Window Gap**: a Pro Gap can also be a Window Gap. When trading a window
  gap setup, **keep the entry aggressive** — the entry line is drawn right
  at/near the gap window rather than waiting for the usual proximal-line
  touch, since the gap itself is the signal.

---

## 19. LOTL — Level On Top of the Level / Level Over the Level (merging multiple levels)

When two same-direction zones sit close together (e.g. a DBR pattern
immediately followed by an RBR pattern, both demand), **merge them into one
combined zone** rather than treating them as two separate levels:

- **Case 1**: A DBR (reversal) pattern's zone sits directly beneath/
  adjacent to a subsequent RBR (continuation) pattern's zone → **merge the
  2 demand zones**. The Distal Line (stop loss) is the bottom of the fresh/
  lower zone; the ideal entry line is kept at the boundary between the two
  merged patterns (the "+" junction point) — this merged, confirmed area is
  the ideal trade location.
- **Case 2**: Two consecutive RBR (continuation) patterns stacked on top of
  each other → again **merge into one combined demand zone**, with entry
  kept at the junction between the two RBR legs and stop loss at the bottom
  of the lower pattern.
- **Case 3 — when NOT to merge**: If the two patterns' price ranges don't
  overlap / sit at a clear distance from each other (a DBR zone here, then
  a separate RBR zone noticeably higher up, with a gap between their
  ranges) — treat them as **different, independent zones**, not merged.
  Only merge zones whose ranges are genuinely touching/overlapping.

---

## 20. Trap Levels

### Bull Trap
Occurs at a **Supply Zone** — this is where traders using conventional
technical analysis (plain support/resistance, without the zone framework)
make the **novice mistake of buying**. Price appears to be ranging/
consolidating just under a resistance level (repeated touches of a
horizontal "resistance" line), tempting conventional traders to buy the
range, but the level is actually a Supply Zone — eventually price reacts
down hard from the supply zone, trapping the novice buyers.

### Bear Trap
The mirror case, at a **Demand Zone** — conventional technical analysts
make the novice mistake of **selling** against a horizontal "support" line
that is actually a Demand Zone. Price ranges just above the support line
repeatedly (tempting novice shorts), then eventually reacts up hard from
the demand zone, trapping the novice sellers.

**The core lesson of this section**: plain horizontal support/resistance
lines that conventional technical analysts trade against are frequently
just the proximal edge of an actual Supply or Demand zone. The zone
framework explains *why* price reacts there (fresh, un-mitigated
buy/sell-side orders) where plain support/resistance treats it as a
self-fulfilling round-number/pivot effect — trading the "obvious" range
breakout or range-fade without checking for the underlying zone is exactly
what produces bull/bear traps.

---

## Transcription completeness note

All **62 pages** of `562885610-GTF-notes.pdf` were rendered to images and
transcribed above, page by page, nothing skipped. The course's own Topics
page (§0) also lists **Support Resistance vs Demand & Supply, Conventional
Patterns vs Demand & Supply, Sectorial Analysis, Conventional Indicators,
Stock scanning with a top-down approach, Stoploss Trailing, and "Putting it
all together"** as chapters — but the 62 pages actually present in this PDF
end at the Bull/Bear Trap section (§20) and do **not** contain content for
those remaining listed topics. If the user has a second part/volume of
these notes covering those chapters, it should be added here the same way
(render → transcribe → append) rather than assumed or fabricated.

---

## How this file should be used by `check-stock-alert`

When judging a scanner alert email (`python_scanner/scanner.py`
`build_alert_msg()` fields — Zone type/prox/dist, Score, Tests, LTF/HTF
Trend, VP tags, Trade levels, Volume/Close labels, Sector/RRG lines):

1. The scanner's **Score** field *is* the GTF Trade Score (§11) — no need
   to recompute Freshness/Strength/Time-at-Base by hand, just apply the
   Entry Type rule (Score 7 → Entry type 1; Score 5–6 → Entry type 2/3;
   below 5 → no trade, and question why the scanner alerted at all since
   its own `ALERT_MIN_SCORE` default is 7.0).
2. The scanner's **LTF Trend / HTF Trend** fields are the GTF trend read
   (§9) — apply the Curve Analysis action rules (§10): High/Very High on
   curve → sell bias; Low/Very Low → buy bias; Equilibrium → defer to
   trend.
3. Check **HTF zone lines** in the email against the Curve Analysis
   caution (§10) — don't take a demand-zone buy signal if price is actually
   sitting near a higher-timeframe supply zone, even if the LTF setup looks
   clean.
4. Check **VP-POC / RRG-Leading tags** as GTF-external empirical edge
   factors (documented in `scan.yml`, not in the GTF notes themselves) —
   additive positive signals, not required.
5. Check **Tests** count against Credibility (§12) — and if the email or
   chart shows this zone sitting very close to another recent zone, apply
   the reliability cases (reaction zone vs. independent zone, good-closing
   override).
6. Always state the **Entry/SL/Target** numbers straight from the email
   (already computed via the 2:1 rule, §4) plus the position size — don't
   recompute independently.
7. Flag staleness: the email has a timestamp: state it, and note CMP may
   have moved since.
