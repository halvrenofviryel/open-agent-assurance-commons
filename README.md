# Open Agent Assurance Commons

Open Agent Assurance Commons (OAAC) is a public-interest project direction for
helping people and small organizations inspect, challenge, recheck, and retain
control over assurance evidence for the AI agents they use.

The intended public benefit is practical: an organization should not need to
trust a model provider, an evaluation vendor, or a new OAAC operator merely to
ask what was tested, what was observed, what remains unknown, whether evidence
is stale, or why a conclusion was accepted.

OAAC is intended to be local-first, inspectable, portable across evaluation
tools, and open to competing implementations. It is not a certification
authority, a universal safety score, or another hosted evidence silo.

## The user problem OAAC owns

Existing tools can run tests and produce records. Claim-preservation work can
keep a conclusion within the bounds of its evidence. Runtime protocols can
separate requests, delivery, execution, and observed effects. A gap remains for
ordinary users:

1. state a practical assurance question;
2. identify the observations needed to answer it;
3. run or import a test through existing tools;
4. inspect bounded evidence and explicit unknowns;
5. contest a source, observer, transformation, or interpretation;
6. preserve disagreement without rewriting history;
7. recheck after the subject or tool changes; and
8. make and revisit a human decision.

That workflow, its local workbench, its public scenario commons, and its plural
stewardship are OAAC's distinct scope.

## One canonical claim repository

[Claim Preservation Profile](https://github.com/halvrenofviryel/claim-preservation-profile)
is the single public repository for Phionyx claim-preservation rules, schemas,
conformance fixtures, validators, source capsules, source adapters, and
mapping-loss records. The useful work from the earlier Claim Commons prototype
has been consolidated there as the non-normative CPP
[`source-capsule`](https://github.com/halvrenofviryel/claim-preservation-profile/tree/main/source-capsule)
component. The earlier repository is archived with a migration pointer; it is
not an OAAC component or a second maintained claim product.

OAAC consumes CPP records through a versioned interface. It does not define a
second claim schema or claim-preservation validator.

[AIREP](https://github.com/halvrenofviryel/ai-runtime-evidence-protocol)
remains an optional, separate source of runtime decision, control-delivery,
execution, and observed-effect records. OAAC can review CPP without AIREP and can
review AIREP-linked cases without requiring a private Phionyx runtime.

## Current status

This repository candidate contains the OAAC architecture, ownership boundary,
machine-readable component map, governance direction, and public/private source
boundary. It does **not** yet contain an integrated OAAC workbench or evidence of
public benefit in use.

Existing public projects are reusable foundations, not proof that OAAC itself is
implemented. The next implementation target is one end-to-end local workflow:

```text
bounded question
  -> existing runner or imported record
  -> CPP source capsule and preservation check
  -> optional AIREP runtime records
  -> OAAC review and contestation record
  -> revision-aware recheck
  -> human decision
```

See [ARCHITECTURE.md](ARCHITECTURE.md), [STATUS.md](STATUS.md),
[ROADMAP.md](ROADMAP.md), [GOVERNANCE.md](GOVERNANCE.md), and
[component-registry.json](component-registry.json). [IP_BOUNDARY.md](IP_BOUNDARY.md)
defines how public OAAC work remains separate from private or commercial
implementations.

## Status vocabulary

- `IMPLEMENTED`: runnable public code exists for the stated narrow role.
- `PARTIAL`: part of the stated role exists; the larger function remains open.
- `REFERENCE`: public work informs the design but is not an OAAC implementation.
- `PLANNED`: architecture only; no working component is claimed.
- `EXTERNAL`: independently owned work used through a bounded interface.

Inclusion does not imply endorsement, partnership, conformance, independent
validation, or production readiness.

## License

This architecture package is released under [Apache-2.0](LICENSE). Linked
projects keep their own licenses. Linking a project does not copy, relicense,
combine, or incorporate its code.
