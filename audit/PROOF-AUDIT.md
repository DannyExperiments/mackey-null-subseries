# Proof audit

## Q3944

- Completeness uses a translation-invariant metric that induces convergence in probability. A Cauchy subsequence with summable successive deviations converges almost surely to a finite measurable variable. The product is complete in its topological group uniformity, and its closed linear span inherits completeness.
- For any scaling, the probability of a nonzero term at its designated coordinate tends to zero. There is no uniform bound on scalar multipliers in this argument.
- For a fixed infinite subsequence S, projection to coordinate S turns its partial sums into independent Bernoulli counts. The telescoping event probability validates almost-sure divergence separately for each S. No simultaneous probability-one event over all S is needed.
- The closed real span of the countable witness has the rational span as a countable dense set. Divergence in the product implies divergence in the subspace.

## Q3946

- Continuous nonnegative bumps separate the zero sets from the complements of their cozero enlargements because the two nonnegative defining functions never vanish simultaneously.
- Compact-finiteness makes the bump sequence vanish eventually on every compact. The limit of a convergent subseries evaluated at any fixed point is the finite sum of its nonzero terms there. The remaining positive tail excludes every remaining core from a suitable neighborhood.
- After scalar thinning, the selected cores give locally uniform convergence by the geometric bound, and the compact-finite enlargements give compact-uniform convergence. The pointwise sum is consequently the limit in the intended function space.
- The density-zero example satisfies all topological hypotheses. The last selected block in a finite initial segment contributes half the length up through its right endpoint. This excludes density-zero complements that omit a tail of the selected blocks.

The original proof hashes, exact finite probability and density checks, Lean kernel output and primary-source reports are separately included. The finite checks are supplementary examples of identities used inside the analytic arguments.
