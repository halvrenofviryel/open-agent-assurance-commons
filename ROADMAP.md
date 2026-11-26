# OAAC public technical roadmap

This roadmap names public-interest outcomes and exit observations. It is not a
promise of dates, adoption, certification, or funding.

## Phase 0 — Remove duplication and make ownership inspectable

- keep all claim rules, schemas, validators, source capsules, adapters, fixtures,
  and mapping-loss work in `claim-preservation-profile`;
- keep the retired Claim Commons repository as an archived migration pointer,
  rather than a second maintained product;
- publish OAAC's distinct ownership boundary and machine-readable component map;
- preserve each linked project's license, version history, and evidence ceiling.

**Exit observation:** a reader can identify exactly one claim repository and can
explain what OAAC adds without describing another claim format.

**Observed 26 November 2026:** CPP `main` contains the non-normative
`source-capsule` component; Claim Commons is archived with a migration pointer;
and this package identifies CPP as the sole canonical claim repository. This
closes the repository-ownership part of Phase 0, not the implementation or
public-benefit work in later phases.

## Phase 1 — Implement one portable review case

- define an assurance-question contract that references, rather than replaces,
  CPP claims;
- define a review/contestation record with immutable evidence references,
  challenges, responses, disagreement, decision, and recheck links;
- import one CPP source capsule and optional AIREP records without collapsing
  finding, processing, applicability, observer, integrity, or human decision;
- validate contracts offline without a mandatory Phionyx-hosted service.

**Exit observation:** the same evidence can be reviewed and challenged by two
independent clients without changing the source record.

## Phase 2 — Build the local-first workbench

- support a short guided path and a full technical path over the same records;
- keep private evidence local unless a user explicitly exports it;
- make scope, non-claims, observer limits, source revision, and unresolved
  disagreement visible before a user acts;
- compare revisions and request a bounded recheck without turning an unavailable
  run into support;
- provide a portable export and import path.

**Exit observation:** usability tests measure whether people correctly distinguish
counter-evidence, missing evidence, processing failure, staleness, and decision.

## Phase 3 — Grow a plural scenario commons

- accept rights-cleared questions, observation requirements, counterexamples,
  fixtures, mappings, and independent reproductions through explicit provenance;
- preserve disagreement and negative reproduction results;
- support multiple runners and multiple OAAC implementations;
- document maintenance, security, deprecation, and compatibility policies.

**Exit observation:** at least one non-Phionyx implementation can run or challenge
a public scenario without private code or permission from a hosted service.

## Phase 4 — Establish durable public stewardship

- define contributor, maintainer, conflict-of-interest, and appeal rules;
- prevent one vendor or implementation from becoming the sole acceptance
  authority;
- measure accessibility, maintenance burden, portability, and public use;
- keep commercial implementations possible without transferring private code or
  proprietary product rights into the commons.

**Exit observation:** governance and interoperability survive beyond one maintainer
and one reference implementation.
