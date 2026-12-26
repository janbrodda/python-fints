from fints.camt_parser import camt053_to_dict


def test_entry_without_dates():
    xml = (b"<Document><Rpt><Acct><Ccy>EUR</Ccy></Acct><Ntry><Amt Ccy='EUR'>0.01</Amt>"
           b"<CdtDbtInd>DBIT</CdtDbtInd></Ntry></Rpt></Document>")
    [entry] = camt053_to_dict(xml)
    assert entry["date"] is None and entry["entry_date"] is None
