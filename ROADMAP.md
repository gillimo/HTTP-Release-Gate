# HTTP Release Gate — Road to v2.0

Our goal is to help reviewers catch release policy changes that silently weaken a check. Keep the measurements fixed, show when the decision changes and verify a proposed correction. Keep live checks small enough to run in CI.

## What to try in 1.1

Use the [checkout walkthrough](docs/policy-review.md) to reproduce a blocked run that passes after a p99 rule disappears. Restore just that rule to verify the cause. Compare a native sample-count change, or evaluate saved k6 data with JSON and JUnit ([#60](https://github.com/ppsudipta/HTTP-Release-Gate/issues/60)).

## Next priorities

1. [Show the evidence in CI](https://github.com/ppsudipta/HTTP-Release-Gate/issues/121). Separate recorded decisions from synthetic examples, even when they disagree.
2. [Catch removed JSON requirements](https://github.com/ppsudipta/HTTP-Release-Gate/issues/122). Reproduce a false pass using a generated HTTP 200 response and the actual response checker.
3. [Review per-route k6 budgets](https://github.com/ppsudipta/HTTP-Release-Gate/issues/123). Demonstrate a checkout failure hidden by an aggregate and compare the result with k6.

Each addition needs a reproducible decision change, an unchanged or stricter control, invalid-input tests and a documented limit. Track how often reviewers can reproduce the finding and report missed cases using sanitized examples.

We defer fixed-rate scheduling, ramp stages and weighted traffic generation (#52, #53 and #58). Use k6 for those workloads and bring the resulting evidence into the review.

## Road to v2.0: future milestones

Our long-term goal is a production-grade, lightweight and high-performance release policy review and validation platform: catch a silent relaxation before it reaches deployment, explain the decision with reproducible evidence, and do so with minimal CI overhead.

The following version milestones are proposed development priorities, not fixed release dates or commitments to ship every item in a specific version. Contributors can help shape the ordering. Security and correctness remain requirements throughout the series.

| Milestone | Focus | Target outcome |
| --- | --- | --- |
| v1.1 (released) | Policy review foundation | Replay supported k6 measurements under two policies, find reproducible decision changes and test individual rule restorations. Keep live local checks available. |
| v1.2 | Policy review depth | Extend supported response requirements and per-route evidence review; separate recorded findings from generated examples in stable, machine-readable output. |
| v1.3 | CI/CD adoption and integrations | Make policy reviews easy to run against trusted base and proposed policies in CI; improve actionable summaries, editor validation, GitLab/Jenkins/Kubernetes examples and safe policy imports. |
| v1.4 | Performance and efficient execution | Establish benchmark baselines, optimize verified bottlenecks, and improve bounded native checks, readiness, latency breakdowns and resource use. |
| v1.5+ | Security, interoperability and release reliability | Strengthen artifact integrity and provenance, SBOMs, cross-platform tests, compatibility contracts, migration guidance and representative CI/CD validation. |
| v2.0 | Production-grade release policy review and validation | Deliver a fast, secure, explainable workflow with a validated policy review engine, trusted evidence handling, supported integrations, measured performance and documented compatibility. |

### v1.2 — Expand the differentiator

- Detect removed or weakened response assertions using reproducible HTTP 200 cases evaluated by the actual checker ([#122](https://github.com/ppsudipta/HTTP-Release-Gate/issues/122)).
- Review supported per-route k6 budgets without combining unrelated samples; check results against the source tool's threshold semantics ([#123](https://github.com/ppsudipta/HTTP-Release-Gate/issues/123)).
- Expose recorded and synthetic findings separately in a read-only CI summary; report unsupported or incomparable input explicitly ([#121](https://github.com/ppsudipta/HTTP-Release-Gate/issues/121)).
- Expand multi-endpoint policy review where comparable measurements and safety boundaries can be established. Verify a proposed restoration against the same counterexample before presenting it.

### v1.3 — Make review part of everyday CI

- Provide practical pull-request policy-diff workflows using a trusted tool revision, minimal permissions and sanitized evidence. Preserve the difference between a policy review result and a release approval.
- Improve policy authoring with schema validation, safe OpenAPI/Postman imports and actionable diagnostics ([#96](https://github.com/ppsudipta/HTTP-Release-Gate/issues/96), [#104](https://github.com/ppsudipta/HTTP-Release-Gate/issues/104)).
- Strengthen CI reporting and examples for GitHub Actions, GitLab CI, Jenkins and Kubernetes, plus standard evidence formats and observability integrations ([#32](https://github.com/ppsudipta/HTTP-Release-Gate/issues/32), [#33](https://github.com/ppsudipta/HTTP-Release-Gate/issues/33), [#41](https://github.com/ppsudipta/HTTP-Release-Gate/issues/41), [#47](https://github.com/ppsudipta/HTTP-Release-Gate/issues/47)).

### v1.4 — Make it fast by design

- Benchmark cold startup, offline policy review, evidence parsing, validation, live execution, report generation, CPU and memory use on a documented reference environment.
- Work toward the aspirational startup and small-policy validation targets in [performance engineering](docs/performance.md); publish measurements and enforce calibrated regression budgets only after establishing baselines.
- Profile and optimize the highest-impact bottlenecks. Preserve exit semantics, request budgets, timeout behavior, privacy and deterministic reporting.
- Improve bounded native checks, suite-wide readiness, warm-up handling and latency breakdowns where evidence supports the design ([#46](https://github.com/ppsudipta/HTTP-Release-Gate/issues/46), [#55](https://github.com/ppsudipta/HTTP-Release-Gate/issues/55), [#57](https://github.com/ppsudipta/HTTP-Release-Gate/issues/57), [#99](https://github.com/ppsudipta/HTTP-Release-Gate/issues/99)).

### v1.5+ — Harden the release contract

- Extend dependency and artifact verification, SBOM coverage and release provenance ([#81](https://github.com/ppsudipta/HTTP-Release-Gate/issues/81)).
- Validate report schemas, artifact identity and compatibility; document trust assumptions and defend against malformed, oversized or mismatched evidence.
- Verify installation and upgrades, portable builds, supported operating systems and representative CI/CD scenarios. Keep the package and core runtime lightweight.
- Publish a compatibility and migration guide for intentional changes; collect reproducible feedback from contributors and voluntary users.

### v2.0 — Release objectives

- **Differentiation:** review supported policy changes against fixed evidence, reproduce newly accepted cases, distinguish real measurements from synthetic examples, and verify proposed rule restorations. Do not claim exhaustive equivalence or automated deployment approval.
- **Speed:** publish reproducible benchmark results and calibrated performance regression budgets for representative workloads.
- **Reliability:** pass required regression, cross-platform, integration and release-verification checks. Demonstrate pass, block, review-findings and invalid-input behavior with documented examples.
- **Security:** verify release artifacts and supply-chain controls, enforce resource bounds and privacy, and resolve critical security findings in the release scope.
- **Usability:** ship stable CLI, policy and report contracts, clear CI integrations, troubleshooting and migration documentation.
- **Scope:** complement k6 and other test tools rather than rebuilding their traffic-generation engines. Keep deployment and rollback under the CI/CD platform's control.

Review the evidence for these objectives before declaring the v2.0 milestone complete. The [issue tracker](https://github.com/ppsudipta/HTTP-Release-Gate/issues) remains the source of truth for individual tasks, designs and implementation status.

## Engineering principles

- **Performance first:** keep startup, policy validation, request dispatch and report generation efficient. Measure improvements rather than relying on speed claims.
- **Predictable decisions:** preserve pass, block and invalid-configuration semantics. Make every decision explainable, with reproducible measurements and explicit limits.
- **Security by design:** keep credentials and sensitive response data out of reports, validate inputs, bound resource use and preserve verified TLS. Respect the local-service and read-only safety boundaries of the existing design.
- **Developer experience:** make the first check simple and advanced policies approachable. Keep the core lightweight and integrations optional.
- **Compatibility:** protect established CLI, Action, policy and reporting contracts; document intentional changes and migration paths.
- **Community:** welcome focused tests, documentation, integrations, performance investigations and new ideas. Give contributors credit and discuss substantial changes before implementation.

## Development priorities

These engineering priorities support the path from v1.x to v2.0. Their order can change as contributors share results.

### Reliable foundations

- Strengthen automated regression tests, cross-platform checks and maintainability.
- Improve policy validation and editor support, including clear configuration errors.
- Strengthen versioned report compatibility and prevent accidental comparison of unrelated checks.
- Advance dependency hygiene, reproducible builds, release provenance and verifiable software inventories.

Related issues: [#70](https://github.com/ppsudipta/HTTP-Release-Gate/issues/70), [#81](https://github.com/ppsudipta/HTTP-Release-Gate/issues/81), [#96](https://github.com/ppsudipta/HTTP-Release-Gate/issues/96), [#102](https://github.com/ppsudipta/HTTP-Release-Gate/issues/102).

### Fast and efficient validation

- Establish reproducible benchmarks for startup, offline validation, controlled request execution, resource use and report generation.
- Optimize verified bottlenecks while preserving exact request budgets, safe concurrency, timeout behavior and deterministic reporting.
- Explore suite-wide readiness, per-endpoint error and latency budgets, warm-up handling and latency breakdowns.
- Track performance regressions and publish benchmark methodology alongside recorded results.

Related issues: [#46](https://github.com/ppsudipta/HTTP-Release-Gate/issues/46), [#55](https://github.com/ppsudipta/HTTP-Release-Gate/issues/55), [#57](https://github.com/ppsudipta/HTTP-Release-Gate/issues/57), [#99](https://github.com/ppsudipta/HTTP-Release-Gate/issues/99), [#100](https://github.com/ppsudipta/HTTP-Release-Gate/issues/100). See the [performance engineering approach](docs/performance.md).

### Integrations and developer workflows

- Improve policy setup, safe local imports, CI reporting and examples.
- Expand practical GitHub Actions, GitLab CI, Jenkins, Docker and Kubernetes workflows while keeping permissions minimal.
- Make existing release evidence easier to consume through standard machine-readable reports and observability integrations.
- Extend offline evaluation only when supported semantics can be checked against the source tool.

Related issues: [#32](https://github.com/ppsudipta/HTTP-Release-Gate/issues/32), [#33](https://github.com/ppsudipta/HTTP-Release-Gate/issues/33), [#41](https://github.com/ppsudipta/HTTP-Release-Gate/issues/41), [#47](https://github.com/ppsudipta/HTTP-Release-Gate/issues/47), [#60](https://github.com/ppsudipta/HTTP-Release-Gate/issues/60), [#104](https://github.com/ppsudipta/HTTP-Release-Gate/issues/104).

### Continuous release criteria for v1.x and v2.0

- Required regression, integration and release verification checks pass for the supported environments.
- Security review and dependency checks find no unresolved critical issues in the release scope.
- Release artifacts are reproducible where supported, with integrity verification and documented installation/upgrade paths.
- Performance benchmarks are reproducible, with measured overhead and documented resource limits.
- Compatibility and any intentional breaking changes are clearly documented.
- Representative CI/CD scenarios demonstrate reliable pass, block and invalid-configuration behavior.
- Documentation, examples and troubleshooting guidance match the shipped interfaces.

HTTP Release Gate focuses on the release decision; the CI/CD platform remains responsible for deployment and rollback. Dedicated performance and load-testing tools remain complementary.

## Help shape the roadmap

Start with [good first issues](https://github.com/ppsudipta/HTTP-Release-Gate/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) or [help wanted issues](https://github.com/ppsudipta/HTTP-Release-Gate/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22). Comment before beginning a task so contributors can coordinate. For a larger feature, open a discussion in an issue with the use case, proposed behavior and one design trade-off.

A focused regression test, a reproducible benchmark or a verified integration example can be just as valuable as a new feature. See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow. Current functionality is documented in the [CLI and YAML reference](docs/usage.md).
