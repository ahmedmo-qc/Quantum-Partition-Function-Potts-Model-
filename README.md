# Quantum Partition Functions & the Potts Model

**Analytic number theory · Computational mathematics · Quantum statistical mechanics**

Research by **Ahmed M. Abdelkhalek** | Pioneer Research Program, July 2025  
Research supervisor: **Prof. Peter Koroteev**, University of California, Berkeley

[Full research thesis](Abdelkhalek%20Research%20paper%20-%20Quantum%20Partition%20Function%20_%20Potts%20Model%20Final%20Draft.pdf) · [Benchmark data](PartitionBenchmark_1_to_5000.csv) · [Convergence notebook](Convergence_test.ipynb) · [Data analysis](Data_Analysis_1.ipynb)

## Abstract

How can a problem originating in enumerative combinatorics be approached through complex analysis, high-performance computing, and quantum statistical mechanics?

This research investigates the integer partition function $p(n)$ from three complementary perspectives: its analytic derivation through the Hardy–Ramanujan circle method and Rademacher's convergent series; its numerical evaluation through exact recurrences, Newton–FFT inversion, asymptotic approximations, and arbitrary-precision arithmetic; and the potential of quantum algorithms for estimating related partition functions in statistical mechanics.

The classical component compares algorithms across Python, C++, Mathematica, Maple, and SageMath, examining numerical accuracy, computational complexity, convergence, and practical runtimes. The quantum component explores the connection between graph-theoretic Potts models, linear codes, character sums, and the Quantum Fourier Transform (QFT). A three-vertex Ising/Potts example and a two-qubit Qiskit Fourier-sampling demonstration serve as proof-of-concept systems.

The distinction between exact number-theoretic partition counting and statistical-mechanical partition-function estimation is central: they share mathematical structures, but the small quantum demonstration does not establish a general quantum algorithm for computing arbitrary $p(n)$.

## Table of contents

- [Research objectives](#research-objectives)
- [Mathematical foundations](#mathematical-foundations)
- [Analytic approaches](#analytic-approaches)
- [Classical computational methods](#classical-computational-methods)
- [Benchmarking and results](#benchmarking-and-results)
- [Quantum partition-function framework](#quantum-partition-function-framework)
- [Three-vertex Ising example](#three-vertex-ising-example)
- [QFT and quantum amplitude estimation](#qft-and-quantum-amplitude-estimation)
- [Repository structure](#repository-structure)
- [Reproducing the project](#reproducing-the-project)
- [Limitations and future work](#limitations-and-future-work)
- [References and citation](#references-and-citation)

## Research objectives

1. Derive the asymptotic growth of $p(n)$ from its generating function using complex analysis.
2. Study the transition from the Hardy–Ramanujan approximation to Rademacher's exact, convergent series.
3. Implement and benchmark classical partition-counting methods across numerical, symbolic, and compiled computational environments.
4. Quantify runtime scaling and numerical accuracy against exact partition counts.
5. Investigate graph-based partition functions using Potts interactions, cocycle codes, and Fourier sampling.
6. Examine where quantum amplitude estimation might reduce estimation-query complexity, and what additional work is required for an end-to-end quantum algorithm.

## Mathematical foundations

### 1. Integer partitions

An integer partition of $n$ is a nonincreasing sequence of positive integers

$$
n=\lambda_1+\lambda_2+\cdots+\lambda_r,
\qquad \lambda_1\geq\lambda_2\geq\cdots\geq\lambda_r>0.
$$

The number of such sequences is $p(n)$, with $p(0)=1$. For example,

$$
p(5)=7,\qquad p(7)=15,\qquad p(10)=42.
$$

Expressing a partition by its multiplicities $m_j\in\mathbb{Z}_{\geq 0}$ gives the equivalent constraint

$$
\sum_{j=1}^{n}j m_j=n.
$$

Euler's generating function is therefore

$$
P(z)=\sum_{n=0}^{\infty}p(n)z^n
=\prod_{j=1}^{\infty}\frac{1}{1-z^j},
\qquad |z|<1.
$$

The product encodes every allowed multiplicity for each part size. Computing the coefficient $[z^n]P(z)$ gives the desired partition number.

### 2. Distinguished partition families

The thesis also introduces partitions into distinct parts, partitions into odd parts, and plane partitions. For example, MacMahon's plane-partition generating function is

$$
\sum_{n=0}^{\infty}PP(n)z^n
=\prod_{j=1}^{\infty}(1-z^j)^{-j}.
$$

These are related but distinct counting problems. The main classical benchmarks in this project concern unrestricted integer partitions $p(n)$.

### 3. Connection to statistical mechanics

In statistical mechanics, a partition function is a weighted sum over configurations:

$$
Z(\beta)=\sum_{\sigma\in\Omega}e^{-\beta H(\sigma)},
\qquad \beta=\frac{1}{k_BT}.
$$

A direct connection to integer partitions appears in a bosonic occupation-number model with excitation energies $j\hbar\omega$, one mode per positive integer $j$, unrestricted occupation numbers, and energies measured relative to the vacuum:

$$
H(\mathbf{m})=\hbar\omega\sum_{j\geq 1}j m_j.
$$

Its partition function is

$$
Z_{\mathrm{bos}}(\beta)
=\prod_{j=1}^{\infty}\sum_{m_j=0}^{\infty}e^{-\beta\hbar\omega j m_j}
=\prod_{j=1}^{\infty}\frac{1}{1-e^{-\beta\hbar\omega j}}.
$$

Setting $z=e^{-\beta\hbar\omega}$ yields

$$
Z_{\mathrm{bos}}(\beta)=P(z)
=\sum_{n=0}^{\infty}p(n)e^{-\beta n\hbar\omega}.
$$

Thus, $p(n)$ is the degeneracy at excitation energy $n\hbar\omega$ in this specific model. This motivates connections with quantum density of states, entropy, and microstate enumeration.

## Analytic approaches

### 1. The Hardy–Ramanujan circle method

Cauchy's coefficient formula converts the integer-counting problem into a contour integral:

$$
p(n)=\frac{1}{2\pi i}\oint_{|z|=r}\frac{P(z)}{z^{n+1}}\,dz,
\qquad 0<r<1.
$$

The analytical derivation in the thesis examines the singular behavior of $P(z)$ near the unit circle, including the dominant contribution close to $z=1$. It uses complex contour deformation, the Riemann–Lebesgue lemma, conformal transformations, and asymptotic estimates.

Under the substitution $z=e^{-t}$ with $t\to0^+$, modular behavior gives the leading approximation

$$
P(e^{-t})\sim
\sqrt{\frac{t}{2\pi}}
\exp\left(\frac{\pi^2}{6t}-\frac{t}{24}\right).
$$

In extracting the coefficient, the dominant exponential has the form

$$
\Phi(t)=nt+\frac{\pi^2}{6t}.
$$

The saddle point satisfies

$$
\Phi'(t_*)=0,
\qquad
t_*=\frac{\pi}{\sqrt{6n}}.
$$

Consequently,

$$
\boxed{
p(n)\sim\frac{1}{4n\sqrt{3}}
\exp\left(\pi\sqrt{\frac{2n}{3}}\right)
}
$$

as $n\to\infty$. The leading formula has relative error of order $O(n^{-1/2})$; it captures the exponential growth but is not generally an exact integer-counting algorithm.

The logarithmic growth also illustrates why numerical representation matters:

$$
\log p(n)\sim\pi\sqrt{\frac{2n}{3}}-\log(4n\sqrt{3}).
$$

The number of bits needed to represent the exact result is of order $\sqrt n$.

### 2. Modular transformations and Rademacher's series

The generating function is connected to the Dedekind eta function:

$$
\eta(\tau)=e^{\pi i\tau/12}
\prod_{m=1}^{\infty}(1-e^{2\pi i m\tau}),
\qquad \operatorname{Im}\tau>0.
$$

For $z=e^{2\pi i\tau}$,

$$
P(z)=\frac{e^{\pi i\tau/12}}{\eta(\tau)}.
$$

Modular transformations, Farey fractions, and Ford circles allow the contour analysis to include contributions from rational points on the unit circle, rather than only the leading singularity.

Rademacher's exact convergent formula can be written as

$$
p(n)=\frac{1}{\pi\sqrt{2}}
\sum_{k=1}^{\infty}A_k(n)\sqrt{k}
\frac{d}{dn}
\left[
\frac{\sinh\left(\frac{\pi}{k}\sqrt{\frac{2}{3}(n-\frac{1}{24})}\right)}
{\sqrt{n-\frac{1}{24}}}
\right].
$$

Here the arithmetic coefficients are

$$
A_k(n)=
\sum_{\substack{0\leq h<k\\(h,k)=1}}
\exp\left(\pi i\,s(h,k)-\frac{2\pi i n h}{k}\right),
$$

where $s(h,k)$ is a Dedekind sum:

$$
s(h,k)=\sum_{r=1}^{k-1}
\left(\left(\frac{r}{k}\right)\right)
\left(\left(\frac{hr}{k}\right)\right).
$$

The sawtooth function $((x))$ equals $x-\lfloor x\rfloor-\tfrac12$ for noninteger $x$, and zero for integer $x$.

Equivalent formulations employ modified Bessel functions of order $3/2$. The research studies numerical evaluation of the character-like arithmetic sums, hyperbolic/Bessel terms, truncation, and precision management. Unlike the leading Hardy–Ramanujan asymptotic, the infinite Rademacher series converges to the exact partition number. A finite truncation requires sufficiently small tail and arithmetic error before rounding to an integer can be certified.

## Classical computational methods

### 1. Euler's pentagonal recurrence

Using Euler's pentagonal number theorem,

$$
\prod_{j=1}^{\infty}(1-z^j)
=\sum_{k\in\mathbb Z}(-1)^k z^{k(3k-1)/2},
$$

and comparing coefficients of $P(z)\prod_j(1-z^j)=1$ gives

$$
p(n)=\sum_{k=1}^{\infty}(-1)^{k+1}
\left[
p\left(n-\frac{k(3k-1)}{2}\right)
+p\left(n-\frac{k(3k+1)}{2}\right)
\right].
$$

With $p(0)=1$ and $p(n)=0$ for negative $n$, this produces an exact dynamic-programming algorithm. There are $O(\sqrt n)$ relevant terms per recurrence, or $O(N^{3/2})$ arithmetic operations to tabulate all values through $p(N)$, excluding the increasing cost of large-integer arithmetic.

### 2. Newton–FFT power-series inversion

Let

$$
B(z)=\prod_{j=1}^{N}(1-z^j),
\qquad P(z)\equiv B(z)^{-1}\pmod{z^{N+1}}.
$$

Starting with $A_1(z)=1$, the Newton iteration

$$
A_{2m}(z)
=A_m(z)\bigl(2-B(z)A_m(z)\bigr)\pmod{z^{2m}}
$$

doubles the number of correct coefficients at every step.

Polynomial multiplication can be accelerated using Fourier convolution:

$$
f*g=\operatorname{IFFT}
\left(\operatorname{FFT}(f)\odot\operatorname{FFT}(g)\right).
$$

With appropriate FFT-based polynomial arithmetic and construction of the truncated denominator, inversion needs $O(N\log N)$ arithmetic operations in the idealized model. Exact integer coefficients require suitable modular arithmetic, sufficient precision, or other error controls. Floating-point FFTs can introduce rounding and cancellation errors.

### 3. Hardy–Ramanujan approximation

The asymptotic expression offers a practical route to estimating the growth of $p(n)$ without calculating all intermediate partition numbers. The project compares leading-term and corrected asymptotic evaluation against exact data, measuring where accuracy becomes sufficient for a given application.

### 4. Rademacher and arbitrary-precision evaluation

The convergent series avoids the intrinsic approximation error of the leading asymptotic. Its computational cost depends on the truncation strategy, efficient evaluation of $A_k(n)$, precision, and fast transcendental/integer arithmetic.

The thesis examines optimized C++/FLINT implementations alongside high-level numerical and symbolic engines. Efficient HRR algorithms can approach soft-$O(\sqrt n)$ bit complexity for a single exact value, in contrast to generating the complete table of smaller counts.

### 5. Comparative overview

| Method | Mathematical target | Complexity / main limitation |
|---|---|---|
| Euler recurrence | Exact table $p(0),\ldots,p(N)$ | $O(N^{3/2})$ arithmetic operations; integer growth |
| Newton–FFT | Power-series coefficients | Approximately $O(N\log N)$ arithmetic operations with fast multiplication; precision and implementation costs |
| Hardy–Ramanujan | Asymptotic estimate of $p(n)$ | Leading relative error $O(n^{-1/2})$ |
| Hardy–Ramanujan–Rademacher (HRR) | Exact $p(n)$ via convergent series and controlled rounding | Efficient implementations approach soft-$O(\sqrt n)$ bit complexity; precision and truncation dependent |
| Built-in partition functions | Reference or optimized exact evaluation | Implementation- and platform-dependent |

The complexities refer to different computational tasks and cost models. In particular, computing every value through $N$ is not the same problem as computing a single value $p(N)$.

## Benchmarking and results

The classical study compares five methods across:

- Python 3.12 / mpmath
- C++17 / FLINT and multiprecision arithmetic
- Wolfram Mathematica 14.1
- Maple 2023
- SageMath / SageCell

The accompanying datasets include method-level timings, exact-value comparisons through $n=5000$, fitted complexity metrics, error summaries, and crossover thresholds. The thesis discusses benchmarks extending to $n=10^6$.

### Accuracy and scaling metrics

Relative error is defined by

$$
\varepsilon(n)=
\frac{|\widehat p(n)-p_{\mathrm{exact}}(n)|}{p_{\mathrm{exact}}(n)}.
$$

Empirical runtime scaling is estimated by log–log regression:

$$
T(n)\approx Cn^{\alpha},
\qquad \log T(n)=\log C+\alpha\log n.
$$

The fitted exponent is a property of the observed implementation and input range, not a substitute for a theoretical complexity proof.

### Representative reported runtime data

The following values are transcribed from **Table 2 of the thesis**, which reports Mathematica-based benchmarks in seconds.

| $n$ | Euler recurrence | HR asymptotic | Built-in | Rademacher series | FFT convolution |
|---:|---:|---:|---:|---:|---:|
| 100 | 0.00299 | 0.00270 | 0.00114 | 0.00528 | 0.0299 |
| 1,000 | 0.0895 | 0.00854 | 0.00359 | 0.0372 | 2.83 |
| 10,000 | 3.09 | 0.0270 | 0.0114 | 0.632 | 309 |

The thesis also reports a fitted exponent near $0.50$ for the optimized C++/FLINT HRR implementation and discusses evaluation at $n=10^6$ on the order of 0.08 s. These figures are thesis-reported, not newly reproduced benchmarks; some high-scale timings and hardware descriptions vary between sections of the draft. Table 4 specifically adapts external timings from Johansson's work. Consult the original datasets and document the environment before using any figures as performance claims.

The central computational observations are:

- Exact recurrences provide a straightforward reference for checking other methods.
- Asymptotic approximations trade exactness for inexpensive evaluation and are most useful at large $n$.
- HRR offers a scalable route to high-precision or exact single-value computation.
- Compiled arithmetic and precision management can matter as much as the choice of mathematical formula.
- The observed FFT implementation may scale differently from ideal FFT-based inversion due to its arithmetic and software overhead.

## Quantum partition-function framework

### 1. The Potts Hamiltonian

Consider a graph $\Gamma=(V,E)$ with $N=|V|$ vertices, $m=|E|$ edges, and $q$ possible spin states at each vertex. For uniform ferromagnetic coupling $J>0$,

$$
H(\sigma)=-J\sum_{(u,v)\in E}\delta_{\sigma_u,\sigma_v},
\qquad
\sigma\in\{0,\ldots,q-1\}^{N}.
$$

The Potts partition function and Gibbs distribution are

$$
Z_\Gamma(\beta)=
\sum_{\sigma\in\{0,\ldots,q-1\}^{N}}
e^{\beta J\sum_{(u,v)\in E}\delta_{\sigma_u,\sigma_v}},
$$

$$
\pi_\beta(\sigma)
=\frac{e^{-\beta H(\sigma)}}{Z_\Gamma(\beta)}.
$$

Direct enumeration has $q^N$ configurations. The research investigates how algebraic structure in the underlying graph can compress the evaluation problem.

### 2. Fortuin–Kasteleyn expansion

For an edge, define $v=e^{\beta J}-1$. Then

$$
e^{\beta J\delta_{\sigma_u,\sigma_v}}
=1+v\delta_{\sigma_u,\sigma_v}.
$$

Expanding over edge subsets $F\subseteq E$ gives the exact random-cluster representation

$$
Z_\Gamma(q,v)=
\sum_{F\subseteq E}q^{k(F)}v^{|F|},
$$

where $k(F)$ is the number of connected components of $(V,F)$, including isolated vertices. This formulation connects statistical-mechanical partition functions to graph-polynomial evaluations.

### 3. Coding-theoretic representation

For prime $q$, let $M$ be the oriented vertex-edge incidence matrix over $\mathbb F_q$. The cocycle (cut) code and its dual cycle code are

$$
C_{\mathrm{cut}}=\operatorname{im}(M^\mathsf{T})\subseteq\mathbb F_q^m,
\qquad
C_{\mathrm{cycle}}=\ker(M).
$$

If $\Gamma$ has $c$ connected components,

$$
\dim C_{\mathrm{cut}}=N-c,
\qquad \dim C_{\mathrm{cycle}}=m-N+c.
$$

For each spin assignment, the vector $M^\mathsf{T}\sigma$ records edge differences. Its Hamming weight $w$ counts disagreeing edges, so the number of agreeing edges is $m-w$.

Define the cut-code weight spectrum

$$
A_w=\left|\{x\in C_{\mathrm{cut}}: \operatorname{wt}(x)=w\}\right|.
$$

Each cut codeword corresponds to $q^c$ spin assignments, giving the exact compressed expression

$$
\boxed{
Z_\Gamma(\beta)=q^c\sum_{w=0}^{m}
A_w e^{\beta J(m-w)}
}
$$

This form is valid independently of any quantum algorithm for obtaining the spectrum. Finding the spectrum efficiently is the remaining computational challenge.

The thesis investigates a structured family of irreducible cyclic cocycle codes (ICCCs), where cyclic symmetry, finite-field characters, and Gauss sums motivate Fourier-based spectrum estimation. The proposed framework uses:

1. Graph encoding and incidence-matrix reduction.
2. Construction and characterization of the cocycle code and its dual.
3. Finite-field character and Gauss-sum representations for suitable code families.
4. Quantum state preparation and Fourier/phase estimation.
5. Classical post-processing of spectral information.
6. Reconstruction of the Potts partition function from the recovered weight spectrum.

The mathematical conditions for efficient state preparation, irreducibility, and reconstruction must be verified for each applicable code family. The two-qubit example is not an implementation of every step of this proposed pipeline.

## Three-vertex Ising example

The quantum section studies the smallest nontrivial graph with a closed cycle: a triangle with three binary spins and three edges, using $q=2$.

$$
V=\{a,b,c\},
\qquad E=\{(a,b),(b,c),(c,a)\}.
$$

There are eight spin configurations, grouped into two energy levels under the Potts-delta convention:

| Configurations | Degeneracy | Agreeing edges | Energy |
|---|---:|---:|---:|
| 000, 111 | 2 | 3 | $-3J$ |
| 001, 010, 011, 100, 101, 110 | 6 | 1 | $-J$ |

Hence,

$$
\boxed{Z(\beta)=2e^{3\beta J}+6e^{\beta J}.}
$$

At $J=\beta=1$, the exact value is approximately $56.4808$.

A binary cut-code generator for this graph is

$$
G=
\begin{pmatrix}
1&0&1\\
0&1&1
\end{pmatrix}.
$$

It produces

$$
C_{\mathrm{cut}}=\{000,101,011,110\}.
$$

Its weight spectrum is

$$
(A_0,A_1,A_2,A_3)=(1,0,3,0).
$$

Substituting this spectrum into the cut-code formula reproduces the direct spin enumeration:

$$
Z(\beta)=2\left(e^{3\beta J}+3e^{\beta J}\right).
$$

This is the reference case against which a quantum-assisted reconstruction should be tested. The spectrum counts edge disagreements, rather than the number of aligned interactions, and each codeword represents two spin assignments.

## QFT and quantum amplitude estimation

### 1. Quantum Fourier Transform

For an $r$-qubit register of dimension $D=2^r$, the QFT acts as

$$
\operatorname{QFT}_D|x\rangle
=\frac{1}{\sqrt D}\sum_{y=0}^{D-1}
e^{2\pi i xy/D}|y\rangle.
$$

The two-qubit demonstration examines the role of phase interference in extracting Fourier information relevant to the proposed character-sum framework.

For the ideal mathematical input described in Section 6.5,

$$
|\psi\rangle=|+\rangle\otimes|-\rangle
=\frac{1}{2}(|00\rangle-|01\rangle+|10\rangle-|11\rangle).
$$

Using the displayed basis order and the full four-dimensional QFT,

$$
\operatorname{QFT}_4|\psi\rangle=|10\rangle.
$$

An implementation must account for Qiskit's qubit ordering and any omitted final SWAP gates when interpreting readout strings. The thesis contains different reported measurement outcomes later in Section 6.5; those should be checked against the actual circuit and analytical reference before they are taken as validation of a Gauss-sum or weight-spectrum reconstruction.

### 2. Amplitude estimation

Quantum amplitude estimation is a separate algorithmic ingredient for estimating a normalized expectation. Suppose a unitary $U$ prepares

$$
U|0\rangle
=\sqrt{1-a}|\psi_0\rangle|0\rangle
+\sqrt a|\psi_1\rangle|1\rangle.
$$

Writing $a=\sin^2\theta$, Grover-type reflections yield the success probability after $j$ amplification steps:

$$
P_j(1)=\sin^2((2j+1)\theta).
$$

Under standard coherent-oracle assumptions, estimating $a$ to additive accuracy $\varepsilon$ requires

$$
O(1/\varepsilon)
$$

queries with quantum amplitude estimation, compared with

$$
O(1/\varepsilon^2)
$$

independent bounded classical samples at fixed confidence.

As a conceptual connection to statistical mechanics, a sequence of inverse temperatures $\beta_0,\ldots,\beta_L$ allows the telescoping identity

$$
Z(\beta_L)=Z(\beta_0)
\prod_{i=0}^{L-1}\frac{Z(\beta_{i+1})}{Z(\beta_i)}.
$$

For a finite system,

$$
\frac{Z(\beta_{i+1})}{Z(\beta_i)}
=\mathbb E_{\sigma\sim\pi_{\beta_i}}
\left[e^{-(\beta_{i+1}-\beta_i)H(\sigma)}\right].
$$

Terms can be normalized and cast as expectation-estimation problems. This is a theoretical motivation for quantum partition-function algorithms, not a benchmark result of the two-qubit QFT circuit.

**Scope:** an $O(1/\varepsilon)$ amplitude-estimation query bound is not an end-to-end runtime bound for integer partition counting. Gibbs-state preparation, oracle realization, normalization, spectral gaps, precision, circuit depth, and classical reconstruction all carry costs.

## Repository structure

Selected files and datasets from the repository:

| Resource | Contents |
|---|---|
| [Research thesis](Abdelkhalek%20Research%20paper%20-%20Quantum%20Partition%20Function%20_%20Potts%20Model%20Final%20Draft.pdf) | Full analytical derivations, benchmarking, quantum framework, and references |
| [Pioneer research evaluation](Abdelkhalek%2C%20Ahmed%20Mohammed%20-%20Pioneer%20Research%20Institute%20Evaluation%202025.pdf) | Research evaluation |
| [Convergence_test.ipynb](Convergence_test.ipynb) | Convergence analysis notebook |
| [Data_Analysis_1.ipynb](Data_Analysis_1.ipynb) | Data analysis notebook |
| [bench_pn.py](bench_pn.py) | Partition benchmark script |
| [build_complexity_metrics.py](build_complexity_metrics.py) | Complexity metrics script |
| [crossover_thresholds.py](crossover_thresholds.py) | Crossover analysis script |
| [composite_plot.py](composite_plot.py) | Composite plotting script |
| [PartitionBenchmark_1_to_5000.csv](PartitionBenchmark_1_to_5000.csv) | Partition benchmark dataset |
| [FFT_vs_Exact_pn_1_to_5000.csv](FFT_vs_Exact_pn_1_to_5000.csv) | FFT accuracy comparisons |
| [HR_vs_Exact_pn_1_to_5000.csv](HR_vs_Exact_pn_1_to_5000.csv) | Hardy–Ramanujan accuracy comparisons |
| [Pentagonal_vs_Exact_pn_1_to_5000.csv](Pentagonal_vs_Exact_pn_1_to_5000.csv) | Euler recurrence comparisons |
| [runtime_comparison_summary.csv](runtime_comparison_summary.csv) | Runtime summary |
| [error_summary.csv](error_summary.csv) · [slope_summary.csv](slope_summary.csv) · [crossover_thresholds.csv](crossover_thresholds.csv) | Aggregated analysis datasets |
| [Euler, FFT.nb](Euler%2C%20FFT.nb) · [Rademacher Simulations.nb](Rademacher%20Simulations.nb) | Mathematica notebooks |
| [eta_fft.mpl](eta_fft.mpl) | Maple source |
| [C++ using FLINT built in pn.csv](C%2B%2B%20using%20FLINT%20built%20in%20pn.csv) | FLINT benchmark results |

Additional CSV files record individual algorithms across Mathematica, Maple, Sage, C++, and Python.

## Reproducing the project

Clone the repository:

~~~bash
git clone https://github.com/ahmedmo-qc/Quantum-Partition-Function-Potts-Model-.git
cd Quantum-Partition-Function-Potts-Model-
~~~

For Python exploration, Python 3.12 is consistent with the original research environment. A recommended starting environment for notebook-based numerical analysis is:

~~~bash
python -m venv .venv
# Windows Git Bash
source .venv/Scripts/activate
# macOS / Linux: source .venv/bin/activate
python -m pip install jupyter numpy pandas scipy matplotlib mpmath sympy
jupyter notebook
~~~

This is a suggested analysis environment, not a tested, pinned dependency specification. Inspect the imports and path settings in each notebook or script and install any additional dependencies before running it.

Suggested order:

1. Read Sections 3–5 of the thesis for the analytic and classical approaches.
2. Open the convergence and analysis notebooks in Jupyter.
3. Inspect the supplied CSV benchmark and accuracy data, then use the Python analysis scripts as appropriate for your environment.
4. Open the corresponding Mathematica or Maple source files for symbolic experiments.
5. For the quantum demonstration, consult Section 6 of the thesis. Qiskit and Qiskit Aer can be installed separately for circuit-level experimentation:

   ~~~bash
   python -m pip install qiskit qiskit-aer
   ~~~

   Verify the circuit against exact three-spin enumeration and the ideal QFT statevector before extending the implementation. The thesis documents the circuit; this README does not assume a separately executable Qiskit notebook is present.

Record hardware, software versions, arithmetic precision, truncation settings, and whether each timing computes a single value or a table of values. Use known exact partition numbers to validate any new numerical measurements.

## Limitations and future work

This project is a combination of mathematical research, classical benchmarks, and a small quantum proof of concept. Several distinctions matter when interpreting its conclusions:

- The unrestricted integer partition function $p(n)$ is a coefficient of a generating function; the Potts function $Z_\Gamma(\beta)$ is a weighted sum over graph spin configurations. A general, complexity-preserving reduction from the former to the latter has not been demonstrated by the triangle example.
- The thesis's cut-space and cycle-space conventions and some reported quantum weight spectra are inconsistent. This README uses the standard incidence-matrix conventions and exact triangle enumeration as the reference.
- The thesis contains differing descriptions of hardware runs and QFT measurements. The two-qubit demonstration should be treated as a simulator-oriented prototype until circuit and execution records are independently checked.
- No practical quantum advantage over optimized classical integer-partition algorithms is established here. The ideal query-complexity comparison is conditional on the necessary coherent oracles and efficient state preparation.
- Rounding, truncation, and bit complexity must be accounted for in high-precision numerical benchmarks.

Future directions include larger graph families with rigorously verified code structure, explicit reductions between counting problems, efficient reversible arithmetic and Gibbs-state preparation, end-to-end quantum resource estimates, noise and error analysis, and reproducible cross-platform benchmark comparisons. Related mathematical directions include plane partitions, modular generating functions, density-of-states calculations, and microstate enumeration.

## References and citation

Selected foundations from the research:

1. G. H. Hardy and S. Ramanujan, *Asymptotic Formulae in Combinatory Analysis* (1918).
2. H. Rademacher, [*On the Partition Function p(n)*](https://doi.org/10.1112/plms/s2-43.4.241) (1937).
3. F. Johansson, [*Efficient Implementation of the Hardy–Ramanujan–Rademacher Formula*](https://arxiv.org/abs/1206.2634) (2012).
4. Z.-Y. Kong and L.-P. Teo, *A Pedagogical Derivation of Rademacher's Convergent Series for the Partition Function* (2020).
5. J. Geraci and D. A. Lidar, *On the Power of Quantum Fourier Sampling* (2008).
6. G. Brassard, P. Høyer, M. Mosca, and A. Tapp, [*Quantum Amplitude Amplification and Estimation*](https://arxiv.org/abs/quant-ph/0005055) (2002).
7. P. Wocjan et al., [*Quantum Speed-up for Approximating Partition Functions*](https://doi.org/10.1103/PhysRevA.80.022340) (2009).

If referencing this project, cite the original research manuscript:

~~~bibtex
@misc{abdelkhalek2025partitions,
  author = {Abdelkhalek, Ahmed M.},
  title = {Quantum, Computational, and Analytical Evaluation of the
           Partition Function p(n) Using Circle Method, Rademacher,
           and Potts Model Qiskit Quantum Circuit},
  year = {2025},
  month = {July},
  note = {Pioneer Research Program, research supervised by Prof. Peter Koroteev},
  url = {https://github.com/ahmedmo-qc/Quantum-Partition-Function-Potts-Model-}
}
~~~

## Acknowledgements

I gratefully acknowledge Prof. Peter Koroteev for his guidance throughout this research, particularly his feedback on the analytic methods, mathematical algorithms, and technical direction of the project. I also thank Pioneer Academics and Oberlin College for supporting the research opportunity.
