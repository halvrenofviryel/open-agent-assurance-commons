# OAAC status

**Status date:** 26 November 2026
**Project state:** public architecture candidate; integrated OAAC implementation
not established.

## Observed public foundations

| Asset | Current role | Evidence boundary |
|---|---|---|
| Claim Preservation Profile | Single canonical claim repository | Public v0.1 experimental profile plus a non-normative `source-capsule` component on `main`; bounded fixtures, validators and tests; no standalone source-capsule release or independent reproduction |
| Measurement Axioms | Measurement discipline | Public doctrine/specification; no claim that OAAC or another implementation conforms |
| AIREP | Optional runtime-evidence layer | Public experimental protocol/tooling; no IETF adoption, certification, or general truth guarantee |
| Two individual Internet-Drafts | Protocol research | Active individual drafts; not IETF standards or endorsements |
| External evaluation runners | Potential source records | Independently maintained; no affiliation, endorsement, or full-format compatibility claim |

The earlier Claim Commons prototype is not a separate OAAC component. Its useful
source-admission work was consolidated under CPP's non-normative
`source-capsule` component. The earlier repository is archived with a migration
pointer. This establishes a maintained-source boundary; it does not establish
OAAC implementation, interoperability, user benefit, or independent validation.

## OAAC capabilities not yet established

- a stable assurance-question contract;
- a review and contestation record;
- a local-first workbench suitable for a small organization;
- a tested CPP-to-OAAC import path;
- an optional, tested AIREP linkage;
- change-triggered rechecks across real subject or tool revisions;
- independent implementation or reproduction;
- usability evidence that people keep finding, processing, applicability, and
  decision states distinct;
- a rights-cleared scenario commons; and
- public stewardship that does not make Phionyx the only decision-maker.

## What the current package does establish

- one canonical repository owns all Phionyx claim-preservation work;
- OAAC owns the human review/contestation/recheck workflow rather than another
  claim schema;
- AIREP remains optional and independently releasable;
- public and private implementations can connect through scoped records without
  automatic source disclosure; and
- every planned capability is labeled as planned rather than presented as a
  finished public system.

These are architecture and project-boundary observations, not user-benefit
results.

## License and product boundary

This umbrella package is Apache-2.0. Linked projects retain their own licenses.
Registry inclusion is a reference, not code incorporation or relicensing. Private
implementations can exchange scoped records through documented contracts without
disclosing their source. No private source, customer data, or product algorithm is
part of this package. See [IP_BOUNDARY.md](IP_BOUNDARY.md).

## Claim ceiling

The strongest current public claim should remain:

> OAAC has a public-interest architecture and explicit ownership boundaries. CPP,
> Measurement Axioms, AIREP, and protocol research provide reusable public
> foundations. No integrated OAAC workbench, user-benefit result, independent
> implementation, or deployment is yet established.
