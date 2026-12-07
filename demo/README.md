# Demo: shared ingestion flow

A small reference demo of one shared ingestion model behind Txvni: each document carries an identifier, a named source, and a kind, the intake applies the same checks to every kind, accepted documents enter one shared index, and a document with empty content is flagged for review.

## How to run it

From the repository root, or from this folder:

```
python3 demo/shared_ingestion_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 10 invented documents of three kinds into one shared ingestion model.
2. It accepts 6 documents and rejects 4 at intake, for a duplicate item, a missing identifier, a missing source, and an unknown kind.
3. It indexes each accepted document with content into one shared index, counted together and by kind.
4. It reports 5 documents indexed and 1 document flagged for review, with the kind printed for each indexed document.
5. All of its built in checks pass.

## What it printed when it was tested

Documents received 10, documents accepted 6, indexed 5, and flagged for review 1. Indexed by kind were memo 2, sheet 1, and filing 2. Rejection reasons were duplicate item, missing identifier, missing source, and unknown kind. D001 was indexed as a memo, D002 as a sheet, D003 as a filing, D004 as a memo, and D006 as a filing, and D005 was flagged for review because its content is empty. All checks passed.

## What the sample data is

Every document identifier, source name, kind, and content line in `shared_ingestion_demo.py` is invented sample data written only to exercise the flow. Nothing here is a real document, real deal, bank, or insurer data, or real product behaviour. A real system would add reading real files, splitting real documents into passages, locating figures inside a source, and recording who approved each record. None of that is modeled here, and the demo calls no network and reads no file from disk.

## Files

1. `shared_ingestion_demo.py`: the demo. The shared ingestion class, the intake rules, the index build, the sample documents, and the built in assertions.
2. `README.md`: this file.
