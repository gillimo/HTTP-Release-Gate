# HTTP Release Gate — Road to v2.0

Our goal is lightweight, explainable release policy intelligence: help reviewers catch changes that silently weaken release checks, keep the measurements fixed, show when a decision changes and verify a proposed correction. Keep live checks small enough to run in CI. The CI/CD platform retains deployment and rollback authority.

## What to try in 1.1

Use the [v1.1.0 checkout walkthrough](https://github.com/ppsudipta/HTTP-Release-Gate/blob/v1.1.0/docs/policy-review.md) to reproduce a blocked run that passes after a p99 rule disappears. Restore just that rule to verify the cause. Compare a native sample-count change, or evaluate saved k6 data with JSON and JUnit ([#60](https://github.com/ppsudipta/HTTP-Release-Gate/issues/60)).

## Next priorities

- Stabilize the next release: resolve release-blocking security findings, review pending contributions, run regression and compatibility checks, and verify documentation and distribution artifacts.
- Already merged on main (unreleased): recorded/synthetic CI summaries ([#121](https://github.com/ppsudipta/HTTP-Release-Gate/issues/121)), removed key/status/header assertions ([#122](https://github.com/ppsudipta/HTTP-Release-Gate/issues/122), [#132](https://github.com/ppsudipta/HTTP-Release-Gate/issues/132)), multi-endpoint native review ([#131](https://github.com/ppsudipta/HTTP-Release-Gate/issues/131)), evidence manifests ([#134](https://github.com/ppsudipta/HTTP-Release-Gate/issues/134)), parser optimization ([#136](https://github.com/ppsudipta/HTTP-Release-Gate/issues/136)) and trusted-base GitLab example ([#138](https://github.com/ppsudipta/HTTP-Release-Gate/issues/138)). See the [unreleased changelog](CHANGELOG.md#unreleased); merged is not the same as published.
- Next policy-review priorities: per-route k6 evidence ([#123](https://github.com/ppsudipta/HTTP-Release-Gate/issues/123)), versioned reports ([#133](https://github.com/ppsudipta/HTTP-Release-Gate/issues/133)) and deeper JSON assertion review ([#165](https://github.com/ppsudipta/HTTP-Release-Gate/issues/165)).
- Performance and supply-chain: startup and review benchmarks ([#135](https://github.com/ppsudipta/HTTP-Release-Gate/issues/135)) and SBOM verification ([#81](https://github.com/ppsudipta/HTTP-Release-Gate/issues/81)).

Each addition needs a reproducible decision change, an unchanged or stricter control, invalid-input tests and a documented limit. Invite contributors to share [sanitized, reproducible examples and screenshots](https://github.com/ppsudipta/HTTP-Release-Gate/issues/166); publish only with permission and label local demonstrations separately from actual project usage.

We defer fixed-rate scheduling, ramp stages and weighted traffic generation (#52, #53 and #58). Use k6 for those workloads and bring the resulting evidence into the review.

## Road to v2.0: future milestones

Our long-term goal is a production-grade, lightweight and high-performance release policy review and validation platform: catch a silent relaxation before it reaches deployment, explain the decision with reproducible evidence, and do so with minimal CI overhead.

The following version milestones are proposed development priorities, not fixed release dates or commitments to ship every item in a specific version. Contributors can help shape the ordering. Security and correctness remain requirements throughout the series.

| Milestone | Focus | Target outcome |
| --- | --- | --- |
| v1.1 (released) | Policy review foundation | Replay supported k6 measurements under two policies, find reproducible decision changes and test individual rule restorations. Keep live local checks available. |
| v1.2 | Policy review depth | Extend supported response requirements and per-route evidence review; stabilize versioned reports and CI summaries. |
| v1.3 | CI/CD adoption and historical replay | Compare fixed historical evidence across proposed policies; make trusted policy review practical in CI, with safe imports and examples. |
| v1.4 | Policy intelligence and performance | Trusted guardrails, bounded policy mutation testing and environment comparisons, with reproducible benchmarks and efficient execution. |
| v1.5+ | Governance, interoperability and release reliability | Time-limited exceptions, audit records, per-finding approvals, opt-in merge gating, team/repository review rules, signed evidence provenance, structural coverage, SBOMs and compatibility contracts. |
| v2.0 | Production-grade release policy intelligence (goal) | Deliver a fast, secure, explainable workflow with a validated policy review engine, trusted evidence handling, supported integrations, measured performance and documented compatibility. |

## Planned feature backlog

These items are proposed, subject to design review, security validation, compatibility and test evidence. They are not shipped capabilities or fixed release commitments.

| Issue | Feature | Intended value | Proposed milestone |
| --- | --- | --- | --- |
| [#157](https://github.com/ppsudipta/HTTP-Release-Gate/issues/157) | Historical release replay | Identify earlier recorded results that would change decision under a proposed policy. | v1.3 |
| [#158](https://github.com/ppsudipta/HTTP-Release-Gate/issues/158) | Trusted policy guardrails | Detect violations of independently supplied mandatory requirements. | v1.4 |
| [#159](https://github.com/ppsudipta/HTTP-Release-Gate/issues/159) | Bounded policy mutation testing | Reveal which changes affect supplied evidence without claiming exhaustive proof. | v1.4 |
| [#160](https://github.com/ppsudipta/HTTP-Release-Gate/issues/160) | Cross-environment comparison | Surface missing, different or incomparable protections across profiles. | v1.4 |
| [#161](https://github.com/ppsudipta/HTTP-Release-Gate/issues/161) | Time-limited exceptions | Track narrowly scoped reviewed deviations with explicit expiry. | v1.5+ |
| [#162](https://github.com/ppsudipta/HTTP-Release-Gate/issues/162) | Audit records | Preserve versioned policy/evidence identities, distinct decisions and limitations. | v1.5+ |
| [#163](https://github.com/ppsudipta/HTTP-Release-Gate/issues/163) | Signed evidence verification | Optionally authenticate provenance using established verification tooling. | v1.5+ |
| [#164](https://github.com/ppsudipta/HTTP-Release-Gate/issues/164) | Structural policy coverage | Compare configured checks with an expected inventory, distinct from measured coverage. | v1.5+ |
| [#165](https://github.com/ppsudipta/HTTP-Release-Gate/issues/165) | Advanced JSON assertion review | Reproduce changes to supported type and array-length requirements with the real classifier. | v1.2 |
| [#172](https://github.com/ppsudipta/HTTP-Release-Gate/issues/172) | Per-finding PR decisions | Approve or reject individual policy findings using authenticated, revision-bound reviewer decisions. | v1.5+ |
| [#173](https://github.com/ppsudipta/HTTP-Release-Gate/issues/173) | Reviewer audit trail | Preserve who decided what and when, with verifiable provenance and revocation. | v1.5+ |
| [#174](https://github.com/ppsudipta/HTTP-Release-Gate/issues/174) | Required breaking-change gate | Fail the configured required check while required findings lack valid approvals. | v1.5+ |
| [#175](https://github.com/ppsudipta/HTTP-Release-Gate/issues/175) | Multi-repository team review | Define trusted reviewer roles and quorum rules independently across repositories. | v1.5+ |

### v1.2 — Expand the differentiator

- Detect removed or weakened response assertions using reproducible HTTP 200 cases evaluated by the actual checker ([#122](https://github.com/ppsudipta/HTTP-Release-Gate/issues/122)).
- Review supported per-route k6 budgets without combining unrelated samples; check results against the source tool's threshold semantics ([#123](https://github.com/ppsudipta/HTTP-Release-Gate/issues/123)).
- Expose recorded and synthetic findings separately in a read-only CI summary; report unsupported or incomparable input explicitly ([#121](https://github.com/ppsudipta/HTTP-Release-Gate/issues/121)).
- Extend synthetic response review to JSON type and array-length assertions ([#165](https://github.com/ppsudipta/HTTP-Release-Gate/issues/165)) and stabilize versioned reporting ([#133](https://github.com/ppsudipta/HTTP-Release-Gate/issues/133)).
- Expand multi-endpoint policy review where comparable measurements and safety boundaries can be established. Verify a proposed restoration against the same counterexample before presenting it.

### v1.3 — Make review part of everyday CI

- Replay evidence across multiple historical releases ([#157](https://github.com/ppsudipta/HTTP-Release-Gate/issues/157)), preserving independence and limits for each run.
- Provide practical pull-request policy-diff workflows using a trusted tool revision, minimal permissions and sanitized evidence. Preserve the difference between a policy review result and a release approval.
- Improve policy authoring with schema validation, safe OpenAPI/Postman imports and actionable diagnostics ([#96](https://github.com/ppsudipta/HTTP-Release-Gate/issues/96), [#104](https://github.com/ppsudipta/HTTP-Release-Gate/issues/104)).
- Strengthen CI reporting and examples for GitHub Actions, GitLab CI, Jenkins and Kubernetes, plus standard evidence formats and observability integrations ([#32](https://github.com/ppsudipta/HTTP-Release-Gate/issues/32), [#33](https://github.com/ppsudipta/HTTP-Release-Gate/issues/33), [#41](https://github.com/ppsudipta/HTTP-Release-Gate/issues/41), [#47](https://github.com/ppsudipta/HTTP-Release-Gate/issues/47)).

### v1.4 — Policy intelligence and performance

- Validate trusted minimum guardrails ([#158](https://github.com/ppsudipta/HTTP-Release-Gate/issues/158)), explore bounded mutation testing ([#159](https://github.com/ppsudipta/HTTP-Release-Gate/issues/159)) and compare explicit environment profiles ([#160](https://github.com/ppsudipta/HTTP-Release-Gate/issues/160)).
- Benchmark cold startup, offline policy review, evidence parsing, validation, live execution, report generation, CPU and memory use on a documented reference environment.
- Work toward the aspirational startup and small-policy validation targets in [performance engineering](docs/performance.md); publish measurements and enforce calibrated regression budgets only after establishing baselines.
- Profile and optimize the highest-impact bottlenecks. Preserve exit semantics, request budgets, timeout behavior, privacy and deterministic reporting.
- Improve bounded native checks, suite-wide readiness, warm-up handling and latency breakdowns where evidence supports the design ([#46](https://github.com/ppsudipta/HTTP-Release-Gate/issues/46), [#55](https://github.com/ppsudipta/HTTP-Release-Gate/issues/55), [#57](https://github.com/ppsudipta/HTTP-Release-Gate/issues/57), [#99](https://github.com/ppsudipta/HTTP-Release-Gate/issues/99)).

### v1.5+ — Harden the release contract

**Proposed free, self-hosted review governance (help wanted):** build per-finding PR decisions ([#172](https://github.com/ppsudipta/HTTP-Release-Gate/issues/172)), auditable reviewer events ([#173](https://github.com/ppsudipta/HTTP-Release-Gate/issues/173)), an opt-in required merge check ([#174](https://github.com/ppsudipta/HTTP-Release-Gate/issues/174)), then multi-repository team review rules ([#175](https://github.com/ppsudipta/HTTP-Release-Gate/issues/175)). The intended open-source implementation has no artificial reviewer or repository caps; GitHub permissions, CI resources, storage and hosting may still have limits or costs. Only authenticated, authorized decisions bound to the exact finding and revision count. Missing, rejected, revoked or stale approvals must not pass the configured gate, and human approval cannot override non-overridable guardrails or substitute for deployment authorization. Contributors can work on these individual issues, coordinate dependencies and propose implementation designs before coding.

- Design expiring exceptions ([#161](https://github.com/ppsudipta/HTTP-Release-Gate/issues/161)), audit records ([#162](https://github.com/ppsudipta/HTTP-Release-Gate/issues/162)), optional signed evidence verification ([#163](https://github.com/ppsudipta/HTTP-Release-Gate/issues/163)) and structural coverage ([#164](https://github.com/ppsudipta/HTTP-Release-Gate/issues/164)). Keep verified facts, supplied metadata, findings and human approvals separate.
- Extend dependency and artifact verification, SBOM coverage and release provenance ([#81](https://github.com/ppsudipta/HTTP-Release-Gate/issues/81)).
- Validate report schemas, artifact identity and compatibility; document trust assumptions and defend against malformed, oversized or mismatched evidence.
- Verify installation and upgrades, portable builds, supported operating systems and representative CI/CD scenarios. Keep the package and core runtime lightweight.
- Publish a compatibility and migration guide for intentional changes; collect reproducible feedback from contributors and voluntary users.

### v2.0 — Release objectives

- **Differentiation:** review supported policy changes against fixed evidence, reproduce newly accepted cases, distinguish real measurements from synthetic examples, and verify proposed rule restorations. Do not claim exhaustive equivalence or automated deployment approval.
- **Speed:** publish reproducible benchmark results and calibrated performance regression budgets for representative workloads.
- **Reliability:** pass required regression, cross-platform, integration and release-verification checks. Demonstrate pass, block, review-findings and invalid-input behavior with documented examples.
- **Security:** verify release artifacts and supply-chain controls, enforce resource bounds and privacy, and resolve release-blocking security findings, including unresolved high-severity alerts in scope.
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

A focused regression test, a reproducible benchmark, a [permissioned screenshot](https://github.com/ppsudipta/HTTP-Release-Gate/issues/166) or a verified integration example can be just as valuable as a new feature. See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow. Current functionality is documented in the [CLI and YAML reference](docs/usage.md).
