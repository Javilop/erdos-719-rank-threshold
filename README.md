# The Erdős–Sauer decomposition bound from rank 262143

**Javi Lopez · 18 December 2026** · [Article](paper.pdf) · [LaTeX](paper.tex) · [Reproduce the checks](checks/README.md) · [GitHub Actions](https://github.com/Javilop/erdos-719-rank-threshold/actions/workflows/verify.yml)

A partial solution to [Erdős Problem 719](https://www.erdosproblems.com/719). For **every** $n$ and $r \ge 262143$, every simple $r$-uniform hypergraph on $n$ vertices admits an edge partition into at most $\mathrm{ex}_r(n,K_{r+1}^{(r)})$ parts, each a single edge or a copy of $K_{r+1}^{(r)}$. This is a sufficient rank threshold. The proof does not settle all smaller ranks or determine an optimal cutoff.

## What changed

The earlier [logarithmic saving](https://github.com/Javilop/erdos-719-large-rank/blob/126dbd6f2eb681180f7837d8fc80ca2bd547385a/logarithm.pdf) gave a sufficient condition of $r+1\ge 2^{1024}$. Here $2^{18}$ suffices. The formal verification in that earlier repository pertains to those earlier theorems.

For a finite family of $k$-sets, a packing has no repeated $(k-1)$-face. A cover is a set of such faces meeting every member by inclusion. We prove that the minimum cover size is at most $(k-1)$ times the maximum packing size for every $k\ge 2^{18}$. The link reduction of Davis and collaborators lets us work at exactly $k=2^{18}$.

1. Simultaneous exchanges either give the cover directly or keep the number of faces needed for private members small.
2. We run a small Turán test on the zero coordinates in a finite-field construction. This gives a random marking with a cap of four. To bound four simultaneous marks we count ordered pairs supported on different representations.
3. Two sampling scales and Shearer's average degree bound for triangle-free graphs control the cost of repairs. The expected saving exceeds one face per packed member in this branch.

## Verification scope

The proof is the written argument in [Sections 1–14](paper.pdf). The supplementary Python checks use rational arithmetic for the inequalities, cross-check estimates at 70 digits, check small local patterns and reject seven altered inputs. These tests do not constitute a formal proof of the theorem.

```sh
python3 -B checks/verify.py
```

The [record](checks/counts.txt) is included. The workflow verifies [file hashes](SHA256SUMS), runs the tests and uploads the transcript. No external Python packages are needed.

## Credit and licences

Javi Lopez directed this work and used OpenAI Codex (GPT-6) extensively for research, proof development, testing, coding and writing. The paper gives the mathematical sources and attribution. See [notices](THIRD-PARTY-NOTICES.md).

The code is under [MIT](LICENSE). The article, source, documentation and check record are under [CC BY 4.0](LICENSE-DATA).
