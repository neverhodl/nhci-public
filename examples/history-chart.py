"""
NeverHodl™ NHCI — History Chart Example
Requires: pip install matplotlib

Plots the NHCI score over the last 30 days with phase color bands.
"""

import json
import urllib.request

# Fetch 30-day history
url = "https://www.neverhodl.com/api/public/nhci/history?days=30"
with urllib.request.urlopen(url) as resp:
    data = json.loads(resp.read().decode())

entries = data.get("data", [])
if not entries:
    print("No data available.")
    exit()

dates = [e["date"] for e in entries]
scores = [e["score"] for e in entries]
prices = [e.get("btc_price_usd", 0) for e in entries]

print(f"NHCI History — {len(entries)} days")
print(f"Score range: {min(scores):.1f} – {max(scores):.1f}")
print(f"Latest: {scores[-1]:.1f} ({entries[-1]['phase']})")
print()

# ASCII mini-chart (works without matplotlib)
width = 50
mn, mx = min(scores), max(scores)
span = mx - mn if mx != mn else 1

for i, (date, score) in enumerate(zip(dates, scores)):
    bar_len = int((score - mn) / span * width)
    bar = "█" * bar_len
    phase = entries[i].get("phase", "")
    print(f"  {date}  {score:5.1f}  {bar}  {phase}")

print()
print("neverhodl.com — Pro-crypto. Pro-timing. Pro-you.")

# Uncomment below for matplotlib chart:
#
# import matplotlib.pyplot as plt
# import matplotlib.dates as mdates
# from datetime import datetime
#
# fig, ax1 = plt.subplots(figsize=(12, 5))
# fig.patch.set_facecolor('#06070A')
# ax1.set_facecolor('#0C1018')
#
# # Phase color bands
# ax1.axhspan(0, 35, alpha=0.1, color='#22C55E', label='Bottom')
# ax1.axhspan(35, 45, alpha=0.08, color='#22C55E')
# ax1.axhspan(45, 65, alpha=0.08, color='#60A5FA')
# ax1.axhspan(65, 75, alpha=0.08, color='#FB923C')
# ax1.axhspan(75, 100, alpha=0.1, color='#EF4444', label='NeverHodl™')
#
# x = [datetime.strptime(d, "%Y-%m-%d") for d in dates]
# ax1.plot(x, scores, color='#E8B84B', linewidth=2, label='NHCI Score')
# ax1.set_ylabel('NHCI Score', color='#E8B84B')
# ax1.set_ylim(0, 100)
# ax1.tick_params(colors='#6B7A99')
# ax1.xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
#
# ax2 = ax1.twinx()
# ax2.plot(x, prices, color='#60A5FA', linewidth=1, alpha=0.5, label='BTC Price')
# ax2.set_ylabel('BTC Price (USD)', color='#60A5FA')
# ax2.tick_params(colors='#6B7A99')
#
# ax1.legend(loc='upper left', facecolor='#0C1018', edgecolor='#1A2535', labelcolor='#9BA8BB')
# plt.title('NeverHodl™ NHCI — 30 Day History', color='#E8EDF5', pad=15)
# plt.tight_layout()
# plt.savefig('nhci-history.png', dpi=150, facecolor='#06070A')
# plt.show()
