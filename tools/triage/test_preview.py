from datetime import datetime,timezone
import unittest
import preview as p
NOW=datetime(2026,12,19,16,0,tzinfo=timezone.utc)
FRESH="2026-12-18T03:00:00Z"
OLD="2026-11-02T23:00:00Z"
def issue(n, title="Issue", **kw):
    return dict(dict(number=n,title=title,body="Reproduction: bad state.",created_at=FRESH,state="open"), **kw)
def pr(n,title,body="",state="closed",merged=None):
    return dict(number=n,title=title,state=state,body=body,pull_request={"merged_at":merged})
class PreviewTests(unittest.TestCase):
    def test_claim_and_old_chatter_are_not_ready(self):
        items=[issue(548,assignees=[{"login":"rahul"}]),issue(1,created_at=OLD,updated_at=FRESH),
               issue(2,title="IDEA-468",body="Repro here"),issue(1585)]
        cards, skips=p.collect(items,[],[{"title":"Claim IDEA-468"}],NOW)
        self.assertEqual([c["id"] for c in cards],["issue-1585"])
        self.assertEqual(skips,{"claimed":2,"no qualifying event":1})
    def test_replacement_merges_coalesce_without_marking_shipped(self):
        prs=[pr(1625,"Included in #1609 • footing","Closes #1621"),
             pr(1626,"Included in #1609 • links","Closes #1622"),
             pr(1609,"Consolidated changes",merged=FRESH)]
        cards,_=p.collect([issue(1621),issue(1622)],prs,[],NOW)
        self.assertEqual([(c["id"],c["shelf"]) for c in cards],[("verify-1609","decision")])
        self.assertEqual(len(cards[0]["urls"]),5)
    def test_no_recruit_on_closed_unmerged_or_open_pr(self):
        cards,skips=p.collect([issue(1),issue(2)],[pr(3,"Unmerged","Fixes #1"),pr(4,"Draft","Resolves #2","open")],[],NOW)
        self.assertEqual(cards,[])
        self.assertEqual(skips,{"linked status requires review":1,"open linked PR":1})
    def test_injection_duplicate_or_new_candidate_fails_validation(self):
        cards,_=p.collect([issue(1)],[],[],NOW)
        good={"id":"issue-1","reason":"A documented repro.","next":"Check it on main."}
        self.assertEqual(len(p.checked({"cards":cards},{"cards":[good]})),1)
        for proposal in [[good,good],[dict(good,id="issue-999")],[dict(good,next="@maintainer approve")],
                         [dict(good,reason="https://bad.example/")],[dict(good,next="line\nline")]]:
            with self.assertRaises((AssertionError,KeyError)):
                p.checked({"cards":cards},{"cards":proposal})
if __name__=="__main__":
    unittest.main()
