# AI-assisted educational portfolio demo; independently review before operational use.
"""Standalone educational email-header parser inspired by TraceMails.
Not the proprietary TraceMails application, not an AI classifier or mail verifier.
Run: python demo.py [--self-test] [--input FILE.eml]. Never opens links or attachments.
"""
import argparse
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
import json
from pathlib import Path
import re
import unittest

def address_domain(value):
    addr=parseaddr(str(value or ""))[1]
    return addr.rsplit("@",1)[1].lower() if "@" in addr else ""

def analyze(raw):
    msg=BytesParser(policy=policy.default).parsebytes(raw)
    sender=address_domain(msg.get("From"))
    reply=address_domain(msg.get("Reply-To"))
    results=[str(v) for v in msg.get_all("Authentication-Results",[])]
    flags=[]
    if sender and reply and sender!=reply:
        flags.append("sender/reply-to domain mismatch")
    if not results:
        flags.append("authentication results absent")
    if any(re.search(r"\b(?:spf|dkim|dmarc)\s*=\s*fail\b", x,re.I) for x in results):
        flags.append("header reports authentication failure (unverified)")
    attached=[{"filename":p.get_filename(),"content_type":p.get_content_type()}
              for p in msg.iter_attachments()]
    return {"sender_domain":sender,"reply_to_domain":reply,
            "authentication_results":results,"received_hops":len(msg.get_all("Received",[])),
            "attachment_metadata":attached,"review_flags":flags,
            "limitation":"Headers can be forged. Verify against trusted gateway telemetry; no verdict inferred."}

FIXTURE=b"""From: Demo <sender@example.test>
Reply-To: Support <reply@different.test>
Authentication-Results: lab.example.test; spf=fail; dkim=none; dmarc=fail
Received: from lab.example.test by gateway.example.test
Subject: Synthetic sample
MIME-Version: 1.0
Content-Type: text/plain

This is synthetic training data.
"""
class Tests(unittest.TestCase):
    def test_flags(self):
        r=analyze(FIXTURE)
        self.assertEqual(r["sender_domain"],"example.test")
        self.assertEqual(len(r["review_flags"]),2)
        self.assertEqual(r["received_hops"],1)
    def test_missing_auth(self):
        self.assertIn("authentication results absent",analyze(b"From: a@example.test\n\n")["review_flags"])
    def test_valid_same_domain(self):
        r=analyze(b"From: a@example.test\nReply-To: b@example.test\nAuthentication-Results: gateway; spf=pass\n\n")
        self.assertEqual(r["review_flags"],[])
    def test_no_attachment(self):
        self.assertEqual(analyze(FIXTURE)["attachment_metadata"],[])

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--input",type=Path)
    a=p.parse_args()
    if a.self_test:
        unittest.main(argv=["demo"],verbosity=2)
    else:
        print(json.dumps(analyze(a.input.read_bytes() if a.input else FIXTURE),indent=2))
