# Proposal: trusted native policy guardrails (#158)

Status: design discussion only. No command, dependency, runtime behavior or deployment authority is introduced by this proposal.

## Use case and trust boundary

A policy review can find no relaxation in supplied evidence while a proposed policy still violates an independently required minimum. CI supplies a guardrail document from its trusted base revision, and compares it with proposed native YAML as data. The proposed revision must not be allowed to replace the trusted document or the checker. This is a separate result from review, evaluate and deployment approval.

## Candidate schema

A dedicated, versioned document, separate from the native release policy:

```yaml
version: 1
endpoints:
  - route: /example
    max-error-pct: 1
    max-p95-ms: 200
    max-p99-ms: 400
    require-key: items
    expect-type: array
    min-items: 1
    expect-status: 200
```

This illustrates syntax for discussion, not a supported command. The native policy remains unchanged. No required port in the guardrail document: it expresses organizational minimums, not a connection configuration. Reuse native YAML field validation and normalization where applicable, retaining existing file and endpoint bounds (64 KiB, twenty endpoints), duplicate-key rejection, no aliases/anchors/tags, and rejection of unknown or unsupported inputs.

For the first version, identify native GET checks internally by their exact validated route, not by mutable display names or list order. Reject ambiguous duplicate route identities in either input. Do not normalize away query components; they can alter meaning. Use deterministic trusted-document ordinal IDs in reports, never routes, headers, raw assertion values or policy contents.

## Comparison semantics to agree before implementation

- Compare normalized percentage ceilings as integer basis points. A native `min-pct: 99` is equivalent to `max-error-pct: 1`; omitted native settings must use the native parser's effective defaults. Equal and stricter ceilings pass. Lower ceilings are stricter. Do not infer measured release quality or compare sample populations from this structural decision.
- A required p95 or p99 must independently exist, in milliseconds, at or below its respective ceiling. Tightening one cannot compensate for removing the other.
- Required endpoint absence is a violation. Exact route matching must survive list reordering; duplicate identities are invalid.
- For supported assertions, require the same selector and compatible constraints. Required status sets can only narrow, minimum item counts increase, maximum item counts decrease, and exact scalar/type/media/header requirements require compatible native semantics. A missing check is a violation. Do not guess equivalence between distinct selectors or unsupported combinations.
- Exit 0 only for valid compliant inputs; 1 for known guardrail violations; 2 for malformed or unsupported comparison. Prefer 2 when an input prevents establishing a valid comparison, even if another independently known violation exists. Stable findings include ordinal identity, rule kind, safe numeric expected/actual values or redacted presence/compatibility markers, and a brief remediation. Never log raw routes or assertion values.

## Acceptance cases

| Trusted requirement | Proposed change | Expected |
| --- | --- | --- |
| max error 1% | max error 5% | 1 |
| max error 1% | min success 99% | 0 |
| max error 1% | max error 0.5% | 0 |
| p95 200 ms and p99 400 ms | p95 150 ms; no p99 | 1 |
| required route and assertion | route or assertion omitted | 1 |
| two distinct routes | reorder both without changes | 0 |
| required route | duplicate identities or malformed YAML | 2 |
| required assertion | unsupported/incomparable combination | 2 |

The tests should exercise the actual native parser and proposed comparison entry point, not a substitute checker. Include a trusted-base CI example where a pinned checker reads the guardrail from a trusted revision and the candidate policy from the PR, with no credentials or network requests. Existing CLI behavior and regression commands must remain unchanged.

## Optional GRF acceptance harness

As a separate opt-in test, [GRF](https://github.com/gillimo/grf-downstream) could express these acceptance cases as executable requirements against the actual checker result. This is a proposal for discussion, not an implementation or a required dependency. It must not duplicate or replace the native validator, change exit semantics, fetch policies remotely, or authorize deployments. If an external harness is not in scope, keep the native guardrails work independent.

This draft is intentionally documentation-only so schema, identity, semantics and optional test scope can be reviewed before any implementation.
