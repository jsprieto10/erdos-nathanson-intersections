# Can four common summands be replaced by three?

**No, in the independent model asked about by Erdős and Nathanson.** This note addresses the first question in [§4, printed p. 105 of their 1986 paper](https://users.renyi.hu/~p_erdos/1986-07.pdf#page=9). It is not a solution of catalog problem #749 or a claim about every deterministic additive basis.

Include each positive integer $k$ independently with probability $\alpha\sqrt{(\log k)/k}$ for all sufficiently large $k$, with fixed $\alpha>0$. Count a summand of $m$ only if its partner is distinct. Almost surely, infinitely many pairs of different sums have exactly four common summands. This happens both for $m<n<2m$ and for $n\ge 2m$; only finitely many pairs have more.

For example, the six integers 2, 3, 4, 7, 8, 9 give four common summands of 10 and 11: 2, 3, 7, 8. The proof counts entire families of such configurations, controls their overlaps, and handles all possible coincidences for the upper bound. It also gives a necessary and sufficient series test for eventually nonincreasing probabilities, including different logarithmic thresholds in the two ranges.

**Scope and prior work.** The special negative answer alone also follows from Sándor’s 2007 Hilbert-cube theorem. See the [deduction and comparison with finite threshold results](RESEARCH.md). The full test distinguishes convergence of $\sum k^2p(k)^6$ near from $\sum k^3p(k)^8$ far for eventually nonincreasing probabilities. The last section treats doubles as well and gives the sharp triple count for an auxiliary model of Larsen and Larsen; it does not re-solve #868.

* [Proof](PROOF.md) — self-contained mathematical argument.
* [Research log](RESEARCH.md) — source, related work, limitations and checks.
* [Finite checks](check.py) — run `python3 -I check.py` with assertions enabled. No external packages, input files or network access. These checks are not the proof.

Prepared for external review at the request of Juan Sebastian Prieto. AI agents developed the argument, wrote the note and code, and carried out the computational checks. No personal human verification, formal certification or peer review is claimed.
