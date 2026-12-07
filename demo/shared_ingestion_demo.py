"""Reference demo: one shared ingestion model for several document kinds.

Every sample identifier and value in this file is invented.
The demo models one idea behind Txvni: one multiuse ingestion
model can serve different kinds of documents when every kind
passes the same intake checks. Each document carries an
identifier, a named source, and a kind. Intake rejects a
missing identifier, a duplicate item, a missing source, and
an unknown kind. Accepted documents enter one shared index,
and a document with empty content is flagged for review
instead of being counted as indexed content.
The demo holds no real data and calls no network.
It is not the Txvni product.
"""


KNOWN_KINDS = ("memo", "sheet", "filing")


class SharedIngestion:
    def __init__(self):
        self.documents = []
        self.indexed = {}
        self.flagged = []
        self.rejected = []

    def add_documents(self, documents):
        for document in documents:
            document_id = document.get("id", "")
            if not document_id or not str(document_id).strip():
                self.rejected.append("missing identifier")
                continue
            if any(existing["id"] == document_id for existing in self.documents):
                self.rejected.append("duplicate item")
                continue
            if not document.get("source"):
                self.rejected.append("missing source")
                continue
            if document.get("kind") not in KNOWN_KINDS:
                self.rejected.append("unknown kind")
                continue
            self.documents.append(document)

    def build_index(self):
        for document in self.documents:
            content = document.get("content", "")
            if not content or not str(content).strip():
                self.flagged.append(document["id"])
                continue
            self.indexed[document["id"]] = document["kind"]
        return self.indexed

    def count_by_kind(self, kind):
        return sum(1 for value in self.indexed.values() if value == kind)


SAMPLE_DOCUMENTS = [
    {"id": "D001", "source": "sample pack A", "kind": "memo", "content": "Deal notes with revenue figures."},
    {"id": "D002", "source": "sample pack B", "kind": "sheet", "content": "Spreadsheet rows with quarterly totals."},
    {"id": "D003", "source": "sample pack C", "kind": "filing", "content": "Filing text with coverage terms."},
    {"id": "D004", "source": "sample pack D", "kind": "memo", "content": "Memo text with risk notes."},
    {"id": "D005", "source": "sample pack E", "kind": "sheet", "content": ""},
    {"id": "D006", "source": "sample pack F", "kind": "filing", "content": "Filing text with reserve figures."},
    {"id": "D002", "source": "sample pack B", "kind": "sheet", "content": "Spreadsheet rows with quarterly totals."},
    {"id": "", "source": "sample pack G", "kind": "memo", "content": "Memo text with no identifier."},
    {"id": "D008", "source": "", "kind": "filing", "content": "Filing text with no source."},
    {"id": "D009", "source": "sample pack H", "kind": "letter", "content": "Letter text with an unknown kind."},
]


def main():
    received = len(SAMPLE_DOCUMENTS)
    ingestion = SharedIngestion()
    ingestion.add_documents(SAMPLE_DOCUMENTS)
    accepted = len(ingestion.documents)
    indexed = ingestion.build_index()

    reasons = []
    for reason in ingestion.rejected:
        if reason not in reasons:
            reasons.append(reason)

    print("Documents received: %d" % received)
    print("Documents accepted: %d" % accepted)
    print("Indexed: %d" % len(indexed))
    print("Flagged for review: %d" % len(ingestion.flagged))
    print("Memo indexed: %d" % ingestion.count_by_kind("memo"))
    print("Sheet indexed: %d" % ingestion.count_by_kind("sheet"))
    print("Filing indexed: %d" % ingestion.count_by_kind("filing"))
    print("Rejection reasons: %s" % ", ".join(reasons))
    for document_id in sorted(indexed):
        print("%s: indexed as %s" % (document_id, indexed[document_id]))
    for document_id in ingestion.flagged:
        print("%s: flagged for review (empty content)" % document_id)

    assert received == 10
    assert accepted == 6
    assert len(indexed) == 5
    assert len(ingestion.flagged) == 1
    assert ingestion.flagged == ["D005"]
    assert ingestion.count_by_kind("memo") == 2
    assert ingestion.count_by_kind("sheet") == 1
    assert ingestion.count_by_kind("filing") == 2
    assert indexed["D001"] == "memo"
    assert indexed["D003"] == "filing"
    assert "duplicate item" in reasons
    assert "missing identifier" in reasons
    assert "missing source" in reasons
    assert "unknown kind" in reasons
    print("All checks passed.")


if __name__ == "__main__":
    main()
