# Shared ingestion pattern

A pattern note and a small runnable reference demo for running one ingestion model across different kinds of documents instead of building a separate intake for each kind. The pattern is drawn from Txvni, an AI deal workspace built by Nirmeet Rao for private equity, hedge fund, and family office teams. Txvni ingests documents and spreadsheets for cited question answering, KPI extraction, risk analysis, benchmarks, IC memos, collaboration, and an audit trail, and it uses one multiuse ingestion model for banks and insurers. He builds AI native products across healthcare, payments, and enterprise SaaS.

## The problem

When each kind of document gets its own intake, the same checks get written many times and they drift apart. One intake requires a source and another forgets it. One intake rejects a duplicate and another accepts it and creates two competing records. A reader then cannot tell whether a document was checked at all, or which set of rules it passed.

The fix is one shared intake that every document kind passes through. The kind of a document decides how it is labelled and routed, but it never decides whether the basic checks apply. Every document carries an identifier and a named source, every identifier is accepted only once, and only known kinds are admitted.

## What the pattern requires

1. Every document carries an identifier, a named source, and a kind. The demo uses three invented kinds: memo, sheet, and filing.
2. Intake rejects a document with no identifier as a missing identifier, a repeated identifier as a duplicate item, a document with no source as a missing source, and a document with an unknown kind as an unknown kind, so one document never receives two competing records and no document is admitted without a source to check it against.
3. Accepted documents of every kind go into one shared index, counted together and also counted by kind, so a lookup can find a document without knowing which intake produced it.
4. A document with empty content is flagged for review by a person instead of being indexed as if it held something, because an empty record would answer later lookups with nothing while looking complete.
5. Routing follows the kind only after the shared checks pass. A document that fails a shared check is rejected for that reason, whatever its kind.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented documents of three kinds into one shared ingestion model. Six documents are accepted, four are rejected at intake, five accepted documents are indexed, and one accepted document is flagged for review because its content is empty. All of its built in checks pass.

The docs folder holds the pattern note: why one shared intake beats separate intakes that drift, why the kind of a document never waives the shared checks, and what the demo does and does not model.

## What this is not

This demo is not the Txvni product and it does not ingest a real document. It works on invented documents in memory only, holds no real deal, bank, or insurer data, and reads no file from disk. No metrics, users, or outcomes are claimed for Txvni here, and all sample documents are labelled invented. A real system would add the steps this demo does not model, such as reading real files, splitting real documents into passages, locating figures inside a source, and recording who approved each record. None of those are modeled here.

## Links

1. Txvni case study: https://github.com/zaczee77/txvni
2. Document ingestion pipeline pattern: https://github.com/zaczee77/document-ingestion-pipeline
3. KPI extraction pattern: https://github.com/zaczee77/kpi-extraction-pattern
4. Portfolio: https://nirmeetrao.com
5. GitHub: https://github.com/Zaczee77
6. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
