# Shared ingestion pattern

## The idea in one paragraph

Ingestion is a promise that a document was checked before it was trusted. That promise only holds if every document passes the same checks, whatever kind it is. In this pattern one ingestion model serves every kind: each document names its source and its kind, each identifier is accepted only once, only known kinds are admitted, and accepted documents land in one shared index. The pattern is drawn from Txvni, where one multiuse ingestion model serves banks and insurers and prepares documents and spreadsheets for cited question answering and KPI extraction.

## Why one shared intake beats separate intakes

Separate intakes drift. A check added to one intake after a mistake is rarely added to the others, so the same mistake returns through a different door. A shared intake makes a fix once and makes it everywhere. It also gives readers one answer to a simple question: what was checked before this document entered the index. When the answer depends on which intake happened to receive the document, the index cannot be trusted as a whole.

## Why the kind never waives the checks

The kind of a document describes what it is, not how trustworthy it is. A filing with no source is no more checkable than a memo with no source. Letting a kind skip a check would turn the kind label into a way around the rules, and the first document that needed the check most would be the one most likely to claim the exemption. Routing may differ by kind after intake. Admission may not.

## Why empty content is flagged instead of indexed

An indexed record with no content looks finished. Later lookups find the record, retrieve nothing, and may report that nothing was found in a document that was in fact never read. Flagging the document for review keeps the gap visible at the moment it can still be fixed, by asking a person to supply the content or withdraw the document.

## Rules the demo enforces

1. Intake accepts each document identifier once. A repeated identifier is rejected as a duplicate item.
2. A document with no identifier is rejected as a missing identifier.
3. A document with no source is rejected as a missing source.
4. A document with a kind outside the known kinds is rejected as an unknown kind.
5. Accepted documents enter one shared index, counted together and by kind.
6. A document with empty content is flagged for review and is not counted as indexed content.

## What the demo shows, and what it does not show

The demo shows the shared intake flow at miniature scale: 10 documents received, 6 accepted, 4 rejected at intake, 5 indexed with content, and 1 flagged for review, with all checks passing. It does not show the Txvni product, real file reading, passage splitting, figure location, or any real document, and it claims no new result. It is a reference implementation of the shared intake check, written in plain Python with no external packages.

## Where the pattern fits

The pattern fits any workflow where more than one kind of document feeds one body of trusted material: deal review, bank and insurer document work, portfolio monitoring, and compliance review. Txvni is the example on his record. The companion patterns in this series cover the ingestion pipeline that prepares documents for use, the grounded answers that cite a source for each answer, and the KPI extraction that reports figures only when a source is present.

## Links

1. Txvni case study: https://github.com/zaczee77/txvni
2. Document ingestion pipeline pattern: https://github.com/zaczee77/document-ingestion-pipeline
3. Grounded answers with citations pattern: https://github.com/zaczee77/grounded-answers-citations
4. Portfolio: https://nirmeetrao.com
5. GitHub: https://github.com/Zaczee77
6. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
