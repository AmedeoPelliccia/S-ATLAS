"""Tests of atlas_build.py on an invented atlas. No content of the real atlas or of S1000D is used.

    python -I -B test_atlas_build.py
"""
import contextlib
import copy
import csv
import importlib.util
import io
import json
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("ab", os.path.join(HERE, "atlas_build.py"))
ab = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ab)


def kind_of(i):
    return {"A": "requirement", "B": "definition", "C": "analysis", "D": "test", "E": "approval", "X": "test"}[i]


def art(i, needs, safety=False, opt=()):
    return {"id": i, "kind": kind_of(i), "name": "Name " + i, "action": "Make " + i, "needs": list(needs),
            "needs_if_present": list(opt), "evolution": "EV1", "safety": safety, "note": ""}


def listed(system, name, sections, ref="Chap 1.2, Table 1"):
    """One system of the standard's list, with one table."""
    return {"code": system, "tables": [{"ref": ref, "name": name, "sections": sections, "ranges": [], "project": [], "reserved": [], "note": ""}]}


def tiny():
    return {
        "atlas": {"id": "T", "version": "0.0.1", "date": "2000-01-01", "status": "Invented.", "purpose_owner_words": "parole", "purpose": "Purpose.", "standard_read": "None."},
        "method_rules": [{"id": "R0", "name": "Safety First", "text": "Safety comes first."}, {"id": "R1", "name": "Other", "text": "Other rule."}],
        "bases": {"S1000D": "standard", "PROFILE": "profile", "PRACTICE": "practice"},
        "kinds": {"requirement": "r", "definition": "d", "analysis": "a", "test": "t", "approval": "p"},
        "evolution_patterns": {"EV1": ["s1", "s2"]},
        "item_locations": {"A": "on the product", "C": "on the bench"},
        "artifact_types": [art("A", []), art("B", ["A"]), art("C", ["B"], True, opt=["D"]), art("D", ["B"]), art("E", ["C"], True), art("X", ["A"])],
        "families": [
            {"id": "F1", "name": "First family", "info_codes": ["040", "041"], "home": "node",
             "s1000d": {"information_set": "Chap 1", "schema": "one", "codes_named_there": ["040"]},
             "needs": [{"artifact": "B", "basis": "PRACTICE", "ref": "", "note": ""}, {"artifact": "C", "basis": "S1000D", "ref": "element", "note": "n"}],
             "gates": [{"artifact": "E", "state": "s2", "basis": "PROFILE", "ref": "approval", "note": ""}], "safety_note": ""},
            {"id": "F2", "name": "Second family", "info_codes": ["520"], "home": "05",
             "s1000d": {"information_set": "Chap 2", "schema": "two", "codes_named_there": []},
             "needs": [{"artifact": "B", "basis": "PRACTICE", "ref": "", "note": ""}],
             "gates": [{"artifact": "D", "state": "s2", "basis": "PRACTICE", "ref": "", "note": ""}], "safety_note": "Nothing here bears on safety."}],
        "archetypes": [],
        "nodes": [
            {"code": "11-10", "label": "First node", "nature": "structure", "sns": "Chap 1.2, Table 1", "scope_note": "Scope one.",
             "families": [{"family": "F1", "where": "A", "info_codes": ["040"]}],
             "not_applicable": [{"family": "F2", "why": "Not here."}], "undecided": [],
             "adds": [{"artifact": "D", "for": ["F1"], "basis": "PRACTICE", "ref": "", "why": "Because."}],
             "shared": [{"artifact": "C", "with": "11-20", "why": "Same analysis."}, {"artifact": "B", "with": "11-90", "why": "Neighbour."}],
             "open": ["An open point."]},
            {"code": "11-20", "label": "Second node", "nature": "system", "sns": "Chap 1.2, Table 1", "scope_note": "Scope two.",
             "families": [{"family": "F1", "where": "A", "info_codes": ["040", "041"]}, {"family": "F2", "where": "C", "info_codes": ["520"]}],
             "not_applicable": [], "undecided": [], "adds": [],
             "shared": [{"artifact": "C", "with": "11-10", "why": "Same analysis."}], "open": []}],
        "sns": {"standard": "S1000D Issue 6", "scope": "an invented list (Chap 1.2)", "carried": "What is carried.",
                "systems": [listed("11", "Eleven", ["11-10", "11-20", "11-90"]),
                            {"code": "12", "tables": [
                                {"ref": "Chap 1.2, Table 2", "name": "Twelve", "sections": [], "ranges": [], "project": [], "reserved": [], "note": ""},
                                {"ref": "Chap 1.2, Table 3", "name": "Twelve, other kind", "sections": ["12-00", "12-10"], "ranges": ["12-20 to 12-40 and 12-60 to 12-70"],
                                 "project": ["12-50"], "reserved": ["12-80"], "note": "A note on this table."}]}]},
        "without_plate": [],
        "profiles": [{"id": "P", "name": "Profile", "scope": "Example.", "editions": ["Edition 1"], "urls": ["https://example.org/a b"],
                      "reading_note": "How the entries were read.",
                      "entries": [{"artifact": "E", "node": "*", "ref": "Para 1", "title": "Title", "read": "content", "note": ""}]}]}


FILES = ["11/11-10.md", "11/11-20.md", "11/README.md", "12/README.md", "README.md", "catalogue.md", "links.csv"]   # what the invented atlas generates


def find(atlas, needle, codes=None):
    return [f for f in ab.validate(atlas, codes) if needle in f]


class Valid(unittest.TestCase):
    def test_tiny_atlas_has_no_finding(self):
        self.assertEqual(ab.validate(tiny()), [])

    def test_each_fault_gives_its_finding(self):
        def missing(a): del a["families"]
        def twice(a): a["artifact_types"].append(art("B", ["A"]))
        def kind(a): a["artifact_types"][1]["kind"] = "poem"
        def pattern(a): a["artifact_types"][1]["evolution"] = "EV9"
        def need(a): a["artifact_types"][1]["needs"] = ["Z"]
        def both(a): a["artifact_types"][2]["needs_if_present"] = ["B"]
        def noname(a): a["artifact_types"][1]["action"] = ""
        def cycle(a): a["artifact_types"][0]["needs"] = ["E"]
        def optcycle(a): a["artifact_types"][3]["needs_if_present"] = ["C"]
        def nogate(a): a["families"][0]["gates"] = []
        def dup(a): a["families"][0]["needs"].append(dict(a["families"][0]["needs"][0]))
        def unknown(a): a["families"][0]["needs"][0]["artifact"] = "Z"
        def basis(a): a["families"][0]["needs"][0]["basis"] = "RUMOUR"
        def noref(a): a["families"][0]["needs"][1]["ref"] = ""
        def state(a): a["families"][0]["gates"][0]["state"] = "s9"
        def codes(a): a["families"][0]["info_codes"] = ["040", "040"]
        def shape(a): a["families"][0]["info_codes"] = ["40"]
        def token(a): a["families"][0]["s1000d"]["codes_named_there"] = ["04z"]
        def safety(a): a["families"][1]["safety_note"] = ""
        def nodecode(a): a["nodes"][0]["code"] = "1110"
        def nature(a): a["nodes"][0]["nature"] = "idea"
        def fam(a): a["nodes"][0]["families"][0]["family"] = "F9"
        def twicefam(a): a["nodes"][0]["undecided"] = [{"family": "F2", "question": "Why?"}]
        def left(a): a["nodes"][0]["not_applicable"] = []
        def why(a): a["nodes"][0]["not_applicable"][0]["why"] = ""
        def question(a):
            a["nodes"][0]["not_applicable"] = []
            a["nodes"][0]["undecided"] = [{"family": "F2", "question": ""}]
        def where(a): a["nodes"][0]["families"][0]["where"] = "Z"
        def nocode(a): a["nodes"][0]["families"][0]["info_codes"] = []
        def alien(a): a["nodes"][0]["families"][0]["info_codes"] = ["520"]
        def addz(a): a["nodes"][0]["adds"][0]["artifact"] = "Z"
        def addwhy(a): a["nodes"][0]["adds"][0]["why"] = ""
        def addbasis(a): a["nodes"][0]["adds"][0]["basis"] = "PROFILE"
        def addrumour(a): a["nodes"][0]["adds"][0]["basis"] = "RUMOUR"
        def addprofile(a): a["nodes"][0]["adds"][0].update(basis="PROFILE", ref="a paragraph")
        def addfor(a): a["nodes"][0]["adds"][0]["for"] = ["F2"]
        def addrule(a): a["nodes"][0]["adds"][0]["artifact"] = "B"
        def evidence(a): a["nodes"][0]["adds"].append({"artifact": "X", "for": [], "basis": "PRACTICE", "ref": "", "why": "Evidence."})
        def absent(a): a["nodes"][0]["shared"][0]["artifact"] = "X"
        def selfshare(a): a["nodes"][0]["shared"][1]["with"] = "11-10"
        def oneway(a): a["nodes"][1]["shared"] = []
        def pz(a): a["profiles"][0]["entries"][0]["artifact"] = "Z"
        def pnode(a): a["profiles"][0]["entries"][0]["node"] = "99-99"
        def pread(a): a["profiles"][0]["entries"][0]["read"] = "heard"
        def ptitle(a): a["profiles"][0]["entries"][0]["title"] = ""
        def pmiss(a): a["profiles"][0]["entries"] = []
        def pfam(a): a["profiles"][0]["entries"][0]["family"] = "F9"
        def pfamlink(a): a["profiles"][0]["entries"][0]["family"] = "F2"
        cases = [
            (missing, "V01", "families"), (twice, "V02", "B: identifier used twice"), (kind, "V03", "unknown kind"), (pattern, "V03", "unknown evolution pattern"),
            (need, "V03", "needs unknown 'Z'"), (both, "V03", "required and as optional"), (noname, "V03", "name or action is empty"),
            (cycle, "V05", "cycle"), (optcycle, "V05", "cycle"), (nogate, "V10", "no need or no gate"), (dup, "V10", "listed twice"),
            (unknown, "V03", "unknown artifact 'Z'"), (basis, "V03", "unknown basis 'RUMOUR'"), (noref, "V03", "has no reference"),
            (state, "V03", "is not a state of E"), (codes, "V04", "empty or repeated"), (shape, "V04", "is not an information code"),
            (token, "V04", "neither an information code nor a pattern"),
            (safety, "V06", "Safety First"), (nodecode, "V12", "not an SNS code"), (nature, "V12", "nature or label"), (fam, "V03", "unknown family 'F9'"),
            (twicefam, "V07", "appears more than once"), (left, "V07", "neither applied"), (why, "V07", "without a reason"), (question, "V07", "without a question"),
            (where, "V04", "no known item location"), (nocode, "V04", "with no information code"), (alien, "V04", "is not a code of F1"),
            (addz, "V03", "adds unknown artifact"), (addwhy, "V09", "without a reason"), (addbasis, "V03", "has no reference"),
            (addrumour, "V03", "unknown basis 'RUMOUR' on D"), (addprofile, "V11", "node 11-10: D rests on a profile"),
            (addfor, "V09", "which is not applied"), (addrule, "V09", "already needs it by rule"), (evidence, "V09", "nothing on the plate uses it"),
            (absent, "V08", "which is not on this plate"), (selfshare, "V08", "which is not another node"), (oneway, "V08", "does not say the same"),
            (pz, "V11", "unknown artifact 'Z'"), (pnode, "V11", "has no plate"), (pread, "V11", "reading level"), (ptitle, "V11", "reference or title missing"),
            (pmiss, "V11", "no profile has an entry for it"), (pfam, "V11", "unknown family 'F9'"),
            (pfamlink, "V11", "family F2 has no link to E that rests on a profile")]
        for fault, rule, words in cases:
            a = tiny()
            fault(a)
            found = ab.validate(a)
            self.assertTrue(any(f.startswith(rule) and words in f for f in found), (fault.__name__, found))

    def test_a_profile_entry_for_the_node_is_enough(self):
        a = tiny()
        a["profiles"][0]["entries"] = [dict(a["profiles"][0]["entries"][0], node=c) for c in ("11-10", "11-20")]
        self.assertEqual(ab.validate(a), [])
        a["profiles"][0]["entries"].pop()
        self.assertEqual(len(find(a, "V11 node 11-20")), 1)

    def test_a_profile_entry_for_the_system_is_enough(self):
        a = tiny()
        a["profiles"][0]["entries"] = [dict(a["profiles"][0]["entries"][0], node="11")]
        self.assertEqual(ab.validate(a), [])
        for code in ("11-10", "11-20"):
            self.assertIn("| E | system 11 | any | Para 1 | Title | content |  |", ab.render_plate(a, code, "f" * 64))
        self.assertIn("| E | system 11 | any | Para 1 | Title | content |  |", ab.render_catalogue(a, "f" * 64))
        a["profiles"][0]["entries"][0]["node"] = "12"                    # a system of the list, and not the system of the plates
        self.assertEqual([len(find(a, f"V11 node {c}")) for c in ("11-10", "11-20")], [1, 1])
        self.assertNotIn("| Para 1 |", ab.render_plate(a, "11-10", "f" * 64))
        self.assertIn("| E | system 12 | any | Para 1 | Title | content |  |", ab.render_catalogue(a, "f" * 64))
        a["profiles"][0]["entries"][0]["node"] = "13"                    # not a system of the list
        self.assertIn("V11 profile P: Para 1: system 13 is not in the standard's list", ab.validate(a))
        a = tiny()                                                       # the entry of a node is not shown on the other nodes of its system
        a["profiles"][0]["entries"] = [dict(a["profiles"][0]["entries"][0], node="11-10"), dict(a["profiles"][0]["entries"][0], node="11", ref="Para 2")]
        self.assertEqual(ab.validate(a), [])
        self.assertIn("| E | 11-10 | any | Para 1 | Title | content |  |\n| E | system 11 | any | Para 2 | Title | content |  |", ab.render_plate(a, "11-10", "f" * 64))
        other = ab.render_plate(a, "11-20", "f" * 64)
        self.assertNotIn("| Para 1 |", other)
        self.assertIn("| E | system 11 | any | Para 2 | Title | content |  |", other)
        self.assertEqual([ab.scope_text(x) for x in ("*", "27", "J27", "27-30", "J27-30")], ["any", "system 27", "system J27", "27-30", "J27-30"])

    def test_information_codes_against_a_list(self):
        self.assertEqual(ab.validate(tiny(), {"040", "041", "520"}), [])
        self.assertEqual(len(find(tiny(), "is not in the list given", {"040", "520"})), 1)

    def test_an_information_code_has_three_characters_and_may_begin_with_a_letter(self):
        atlas = tiny()
        own = list(atlas["families"][0]["info_codes"])
        atlas["families"][0]["info_codes"] = own + ["C13"]
        atlas["families"][0]["s1000d"]["codes_named_there"] += ["C1Y"]
        self.assertEqual(ab.validate(atlas), [])
        self.assertEqual(ab.validate(atlas, {"040": "defined", "041": "defined", "520": "defined", "C13": "defined"}), [])
        self.assertEqual(len(find(atlas, "information code C13 is not in the list given", {"040", "041", "520"})), 1)
        for bad in ("40", "0400", "c13", "04z", "04 ", "0-4"):
            atlas["families"][0]["info_codes"] = own + [bad]
            self.assertEqual(len(find(atlas, "is not an information code")), 1, bad)

    def test_a_chapter_can_name_a_code_with_letters(self):
        atlas = tiny()
        atlas["families"][0]["s1000d"]["codes_named_there"] = ["00V", "0A7", "04Y", "C00", "XXX"]
        self.assertEqual(ab.validate(atlas), [])
        for bad in ("04", "0400", "04-", "04z", "c00", " 40", ""):
            atlas["families"][0]["s1000d"]["codes_named_there"] = [bad]
            self.assertEqual(len(find(atlas, "neither an information code nor a pattern")), 1, bad)

    def test_status_of_information_codes(self):
        listed = {"040": "defined", "041": "defined, not for new projects", "520": ""}
        found = ab.validate(tiny(), listed)
        self.assertEqual(found, ["V13 family F1: information code 041 has the status 'defined, not for new projects' in the list given"])
        self.assertEqual(ab.validate(tiny(), {"040": "defined", "041": "defined", "520": "defined"}), [])
        self.assertEqual(ab.validate(tiny(), {"040": "", "041": "", "520": ""}), [])
        self.assertEqual(len(find(tiny(), "is not in the list given", {"040": "defined", "520": "defined"})), 1)

    def test_a_node_of_the_whole_product(self):
        atlas = tiny()
        atlas["nodes"][0]["nature"] = "product"
        self.assertEqual(ab.validate(atlas), [])
        self.assertIn("product", ab.NATURES)

    def test_safety_note_is_needed_only_without_a_safety_artifact(self):
        a = tiny()
        a["families"][0]["safety_note"] = ""
        self.assertEqual(find(a, "V06"), [])
        a["artifact_types"][2]["safety"] = a["artifact_types"][4]["safety"] = False
        self.assertEqual(len(find(a, "V06 family F1")), 1)

    def test_shared_with_a_node_without_plate_needs_no_mirror(self):
        a = tiny()
        self.assertEqual(find(a, "11-90"), [])

    def test_node_code_may_carry_a_material_item_category_code(self):
        for good in ("11-10", "J23-00", "A1-B2"):
            self.assertTrue(ab.NODE.match(good), good)
        for bad in ("1110", "11-1", "11-100", "JJ23-00", "11_10", "11-1a"):
            self.assertFalse(ab.NODE.match(bad), bad)
        a = tiny()
        for n in a["nodes"]:
            for sh in n["shared"]:
                if sh["with"] == "11-20":
                    sh["with"] = "J11-20"
        a["nodes"][1]["code"] = "J11-20"
        a["sns"]["systems"].append(listed("J11", "Eleven, civil", ["J11-20"]))
        self.assertEqual(ab.validate(a), [])
        self.assertIn("J11/J11-20.md", ab.outputs(a, "f" * 64))
        self.assertIn("J11/README.md", ab.outputs(a, "f" * 64))
        for good in ("11", "J23", "A1"):
            self.assertTrue(ab.SYSTEM.match(good), good)
        for bad in ("1", "JJ23", "11-10", "1a", ""):
            self.assertFalse(ab.SYSTEM.match(bad), bad)
        for good in ("Chap 8.2.5, Table 40", "Chap 8, Table 3"):
            self.assertTrue(ab.TABLE_REF.match(good), good)
        for bad in ("Table 40", "Chap 8.2.5 Table 40", "Chap 8.2.5, Table", "Chap 8.2.5, Table 40 ", "chap 8.2.5, Table 40", "Chap 8..5, Table 4"):
            self.assertFalse(ab.TABLE_REF.match(bad), bad)

    def test_standards_list_is_checked(self):
        def found(change):
            a = tiny()
            change(a)
            return ab.validate(a)
        table3 = lambda a: a["sns"]["systems"][1]["tables"][1]
        table1 = lambda a: a["sns"]["systems"][0]["tables"][0]
        self.assertEqual(found(lambda a: a.pop("sns")), ["V01 source: section 'sns' is missing"])
        self.assertEqual(found(lambda a: a.pop("without_plate")), ["V01 source: section 'without_plate' is missing"])
        for key in ("standard", "scope", "carried"):
            self.assertEqual(found(lambda a: a["sns"].update({key: ""})), [f"V12 list of systems: '{key}' is missing or empty"])
        self.assertIn("V12 list of systems: 'systems' is missing or empty", found(lambda a: a["sns"].update(systems=[])))
        self.assertEqual(found(lambda a: a["sns"]["systems"].append(listed("1", "One", []))), ["V12 system '1': not a system code"])
        self.assertEqual(found(lambda a: a["sns"]["systems"].append(listed("11", "Again", []))), ["V12 system 11: listed twice"])
        self.assertEqual(found(lambda a: a["sns"]["systems"][1].update(tables=[])), ["V12 system 12: no table"])
        self.assertEqual(found(lambda a: table3(a).update(ref="Table 3")), ["V12 system 12: 'Table 3' is not a chapter and a table"])
        self.assertEqual(found(lambda a: table3(a).update(ref="Chap 1.2, Table 2")), ["V12 system 12: Chap 1.2, Table 2 listed twice"])
        self.assertEqual(found(lambda a: table3(a).update(name="")), ["V12 system 12, Chap 1.2, Table 3: the name is empty"])
        self.assertEqual(found(lambda a: table3(a)["sections"].append("13-30")), ["V12 system 12, Chap 1.2, Table 3: '13-30' is not a section of this system"])
        self.assertEqual(found(lambda a: table3(a)["sections"].append("12-1a")), ["V12 system 12, Chap 1.2, Table 3: '12-1a' is not a section of this system"])
        self.assertEqual(found(lambda a: table3(a).update(sections=["12-10", "12-00"])), ["V12 system 12, Chap 1.2, Table 3: the sections are not in order, or one is listed twice"])
        self.assertEqual(found(lambda a: table3(a).update(sections=["12-00", "12-00", "12-10"])), ["V12 system 12, Chap 1.2, Table 3: the sections are not in order, or one is listed twice"])
        for key in ("ranges", "project", "reserved"):
            for wrong in ("12-20 thru 12-40", "11-20 to 11-40", "12-20 to", "12-20 and", "12-2", "12-20 to 12-40 and 11-60"):
                self.assertEqual(found(lambda a: table3(a)[key].append(wrong)),
                                 [f"V12 system 12, Chap 1.2, Table 3: '{wrong}' under '{key}' is not a section or a range of this system"])
            self.assertEqual(found(lambda a: table3(a)[key].append("12-00")), [f"V12 system 12, Chap 1.2, Table 3: 12-00 is a section and stands under '{key}' too"])
            self.assertEqual(found(lambda a: table3(a)[key].append("12-90")), [])
            self.assertEqual(found(lambda a: table3(a)[key].append("12-85 to 12-90 and 12-95")), [])
        self.assertEqual(found(lambda a: table1(a).update(sections=["11-10", "11-90"])),
                         ["V12 node 11-10: shares C with 11-20, which is not a section in the standard's list", "V12 node 11-20: not a section in the standard's list"])
        self.assertEqual(found(lambda a: a["nodes"][0].update(sns="Chap 1.2, Table 7")), ["V12 node 11-10: names 'Chap 1.2, Table 7', and the list has it in Chap 1.2, Table 1"])
        self.assertEqual(found(lambda a: a["sns"]["systems"][0]["tables"].append(dict(table1(a), ref="Chap 1.2, Table 9", name="Other"))), [])   # a section may stand in two tables of its system

    def test_sections_without_a_plate_are_checked(self):
        def found(entries):
            a = tiny()
            a["without_plate"] = entries
            return ab.validate(a)
        self.assertEqual(found([{"code": "11-90", "why": "A reason."}]), [])
        self.assertEqual(found([{"code": "11-95", "why": "A reason."}]), ["V13 section '11-95': without a plate, and not a section in the standard's list"])
        self.assertEqual(found([{"code": "11-10", "why": "A reason."}]), ["V13 section 11-10: has a plate and is listed among the sections without one"])
        self.assertEqual(found([{"code": "11-90", "why": ""}]), ["V13 section 11-90: without a plate, and no reason is given"])
        self.assertEqual(found([{"code": "11-90", "why": "A reason."}, {"code": "11-90", "why": "Another."}]), ["V13 section 11-90: listed twice among the sections without a plate"])
        self.assertEqual(found([{"code": "12-20", "why": "A reason."}]), ["V13 section '12-20': without a plate, and not a section in the standard's list"])   # a range is not a section

    def test_reference_is_not_asked_of_practice(self):
        a = tiny()
        a["families"][0]["needs"][0]["ref"] = ""
        self.assertEqual(ab.validate(a), [])


class Computation(unittest.TestCase):
    def test_named_by(self):
        self.assertTrue(ab.named_by("250", ["250"]))
        self.assertTrue(ab.named_by("250", ["010", "2YY"]))
        self.assertTrue(ab.named_by("257", ["25Y"]))
        self.assertTrue(ab.named_by("421", ["4XX"]))
        self.assertFalse(ab.named_by("260", ["25Y"]))
        self.assertFalse(ab.named_by("350", ["2YY", "351"]))
        self.assertFalse(ab.named_by("250", []))
        self.assertTrue(ab.named_by("C13", ["C1Y"]))
        self.assertTrue(ab.named_by("C13", ["YYY"]))

    def test_two_codes_of_the_standard_end_in_a_pattern_letter(self):
        self.assertTrue(ab.named_by("00X", ["00X"]))
        self.assertTrue(ab.named_by("00Y", ["040", "00Y"]))
        self.assertFalse(ab.named_by("00E", ["00X"]))                # the token is the code 00X, not a pattern for every code in 00
        self.assertFalse(ab.named_by("005", ["00Y"]))
        self.assertFalse(ab.named_by("00X", ["00Y"]))
        self.assertTrue(ab.named_by("00E", ["0XX"]))                 # any other token with X or Y stays a pattern
        self.assertTrue(ab.named_by("00X", ["0YY"]))

    def test_closure_takes_required_needs_only(self):
        m = ab.Model(tiny())
        self.assertEqual(m.closure({"C"}), {"A", "B", "C"})
        self.assertEqual(m.closure({"E", "X"}), {"A", "B", "C", "E", "X"})

    def test_optional_need_counts_only_when_present(self):
        m = ab.Model(tiny())
        self.assertEqual(m.edges("C", {"A", "B", "C"}), ["B"])
        self.assertEqual(m.edges("C", {"A", "B", "C", "D"}), ["B", "D"])
        self.assertEqual(m.edges("C"), ["B", "D"])

    def test_order_puts_an_artifact_after_what_it_needs(self):
        m = ab.Model(tiny())
        self.assertEqual(m.order({"A", "B", "C", "D", "E"}), ["A", "B", "D", "C", "E"])
        self.assertEqual(m.order({"A", "B", "C", "E"}), ["A", "B", "C", "E"])
        self.assertEqual(m.order({"X", "A", "B"}), ["A", "B", "X"])

    def test_plate_links_and_sets(self):
        m = ab.Model(tiny())
        p = m.plate("11-10")
        self.assertEqual([(l[0], l[1], l[2], l[3], l[4]) for l in p["links"]],
                         [("F1", "B", "need", "", "rule"), ("F1", "C", "need", "", "rule"), ("F1", "E", "gate", "s2", "rule"), ("F1", "D", "need", "", "plate")])
        self.assertEqual(p["present"], {"A", "B", "C", "D", "E"})
        self.assertEqual(p["from_rules"], {"A", "B", "C", "E"})
        self.assertEqual(p["order"], ["A", "B", "D", "C", "E"])
        self.assertEqual(p["evidence"], [])

    def test_evidence_only_addition(self):
        a = tiny()
        a["nodes"][0]["adds"] = [{"artifact": "D", "for": [], "basis": "PRACTICE", "ref": "", "why": "Evidence."}]
        self.assertEqual(ab.validate(a), [])
        p = ab.Model(a).plate("11-10")
        self.assertEqual(p["evidence"], ["D"])
        self.assertEqual(p["present"], {"A", "B", "C", "D", "E"})
        s = ab.Model(a).stats("11-10")
        self.assertEqual((s["links_rule"], s["links_plate"], s["evidence_only"]), (3, 0, 1))
        self.assertAlmostEqual(s["share_links"], 0.75)
        rows = [r for r in ab.flat_rows(a) if r["role"] == "evidence"]
        self.assertEqual([(r["node"], r["family"], r["artifact"], r["origin"], r["note"]) for r in rows], [("11-10", "", "D", "plate", "Evidence.")])
        self.assertIn("| D | Name D | compliance evidence | Evidence. | PRACTICE |", ab.render_plate(a, "11-10", "f" * 64))

    def test_stats(self):
        m = ab.Model(tiny())
        s = m.stats("11-10")
        self.assertEqual((s["links_rule"], s["links_plate"], s["artifacts"], s["artifacts_rule"]), (3, 1, 5, 4))
        self.assertAlmostEqual(s["share_links"], 0.75)
        self.assertAlmostEqual(s["share_artifacts"], 0.8)
        s = m.stats("11-20")
        self.assertEqual((s["links_rule"], s["links_plate"]), (5, 0))
        self.assertAlmostEqual(s["share_links"], 1.0)

    def test_notes_list_unused_types(self):
        self.assertEqual(ab.notes(tiny()), ["artifact types on no plate of this issue: X"])


class Rendering(unittest.TestCase):
    def test_plate_shows_matrix_marks_and_mirror(self):
        text = ab.render_plate(tiny(), "11-10", "f" * 64)
        self.assertTrue(text.startswith("# 11-10 · First node\n\n[System 11](README.md) · [All systems](../README.md) · [Catalogue](../catalogue.md) · [Method](../../METHOD.md)\n\n## In short\n"))
        self.assertIn("## Document control\n\n| Field | Value |\n| --- | --- |\n| Document ID | ATLAS-PLT-11-10 |\n| Version | content ", text)
        self.assertLess(text.index("## 9. How the node's own artifacts connect"), text.index("## Document control"))     # the content first, the table that identifies it last
        self.assertIn("| Node | 11-10, as S1000D Issue 6 lists it (Chap 1.2, Table 1). The nature in brackets is the atlas's own classing. |", text)
        self.assertTrue(text.endswith("The nature in brackets is the atlas's own classing. |\n\nNothing on this plate is ratified.\n"))
        self.assertIn("Not applicable, as this plate says:\n\n- F2 (Second family): Not here.\n", text)
        self.assertNotIn("by a rule written once", text)                                    # nothing on this plate comes from an archetype or from a family
        self.assertIn("| F1 | First family | 040 | on the product | the node | Chap 1 | plate |", text)
        self.assertIn("| B | Name B | N |", text)
        self.assertIn("| ▲ C | Name C | N |", text)
        self.assertIn("| D | Name D | n |", text)
        self.assertIn("| ▲ E | Name E | G |", text)
        self.assertIn("- F2 (Second family): Not here.", text)
        self.assertIn("| C | [11-20](../11/11-20.md) | yes | Same analysis. |", text)      # a node that has a page is a link
        self.assertIn("| B | 11-90 | not yet | Neighbour. |", text)                           # a node without a page is not
        self.assertIn("| B | 11-90 | not yet | Neighbour. |", text)
        self.assertIn("| 3 | D | Name D | test | Make D | B | EV1 | — |", text)
        self.assertIn("| 4 | ▲ C | Name C | analysis | Make C | B, D | EV1 | 11-20 |", text)
        self.assertIn("| EV1 | s1 → s2 |", text)
        self.assertIn('  D["D *"]', text)
        self.assertIn("  D --> C", text)
        self.assertIn("| E | any | any | Para 1 | Title | content |  |", text)
        self.assertIn("Profile P (Profile). How the entries were read.", text)
        self.assertIn("| Share of the plate that comes from the common rules (links) | 75% |", text)

    def test_profile_entry_of_another_node_stays_off_the_plate(self):
        a = tiny()
        a["profiles"][0]["entries"].append({"artifact": "C", "node": "11-20", "ref": "Para 2", "title": "Other", "read": "title", "note": ""})
        self.assertEqual(ab.validate(a), [])
        self.assertNotIn("Para 2", ab.render_plate(a, "11-10", "f" * 64))
        self.assertIn("| C | 11-20 | any | Para 2 | Other | title |  |", ab.render_plate(a, "11-20", "f" * 64))

    def test_profile_entry_of_an_artifact_that_is_not_on_the_plate_stays_off_it(self):
        a = tiny()
        a["profiles"][0]["entries"].append({"artifact": "X", "node": "*", "ref": "Para 4", "title": "Absent", "read": "title", "note": ""})
        self.assertEqual(ab.validate(a), [])
        self.assertNotIn("Para 4", ab.render_plate(a, "11-10", "f" * 64))
        self.assertIn("| X | any | any | Para 4 | Absent | title |  |", ab.render_catalogue(a, "f" * 64))

    def test_profile_entry_of_a_family_shows_only_where_the_family_is_applied(self):
        a = tiny()
        a["families"][1]["gates"].append({"artifact": "E", "state": "s2", "basis": "PROFILE", "ref": "approval", "note": ""})
        a["profiles"][0]["entries"].append({"artifact": "E", "node": "*", "family": "F2", "ref": "Para 3", "title": "Second", "read": "content", "note": ""})
        self.assertEqual(ab.validate(a), [])
        self.assertNotIn("Para 3", ab.render_plate(a, "11-10", "f" * 64))
        self.assertIn("| E | any | F2 | Para 3 | Second | content |  |", ab.render_plate(a, "11-20", "f" * 64))
        self.assertIn("| E | any | F2 | Para 3 | Second | content |  |", ab.render_catalogue(a, "f" * 64))
        self.assertIn("How the entries were read.", ab.render_catalogue(a, "f" * 64))

    def test_second_plate_publishes_under_the_generic_system(self):
        text = ab.render_plate(tiny(), "11-20", "f" * 64)
        self.assertIn("| F2 | Second family | 520† | on the bench | generic system 05 | Chap 2 |", text)
        self.assertIn("| F1 | First family | 040, 041† | on the product | the node | Chap 1 |", text)
        self.assertIn("| D | Name D |  | G |", text)

    def test_index_counts_links_by_basis(self):
        text = ab.render_catalogue(tiny(), "f" * 64)
        self.assertIn("| rule | 2 | 2 | 4 | 8 |", text)
        self.assertIn("| plate | 0 | 0 | 1 | 1 |", text)
        self.assertIn("| all | 2 | 2 | 5 | 9 |", text)
        self.assertIn("| F1 | First family | 040, 041 | the node | Chap 1 | 1 of 2 | 041 | one |", text)
        self.assertIn("| F2 | Second family | 520 | generic system 05 | Chap 2 | 0 of 1 | 520 | two |", text)
        self.assertIn("Named: 1 of 3 codes.", text)
        self.assertNotIn("- F1:", text)
        a = tiny()
        a["families"][0]["s1000d"].update(codes_named_there=["0YY"], anchor_note="A remark.")
        text = ab.render_catalogue(a, "f" * 64)
        self.assertIn("| F1 | First family | 040, 041 | the node | Chap 1 | 2 of 2 | — | one |", text)
        self.assertIn("Named: 2 of 3 codes.", text)
        self.assertIn("- F1: A remark.", text)
        self.assertIn("- <https://example.org/a%20b>", text)
        self.assertTrue(text.startswith("# Catalogue: rules, families and artifact types\n\n[All systems](README.md) · [Method](../METHOD.md)\n\n## 1. Purpose\n"))
        self.assertIn("## Document control\n\n| Field | Value |\n| --- | --- |\n| Document ID | ATLAS-CAT |", text)
        self.assertIn("| Standard read | None. |", text)
        self.assertIn("## 1. Purpose\n\nPurpose.\n", text)
        self.assertNotIn("parole", "".join(ab.outputs(a, "f" * 64).values()))             # the owner's words stay in the source; the pages are in one language
        self.assertEqual([line for line in text.splitlines() if line.startswith("## ")],
                         ["## 1. Purpose", "## 2. Rules of the method (proposal)", "## 3. Families of information codes", "## 4. Common rules: what each family needs",
                          "## 5. Archetypes", "## 6. Artifact types", "## 7. Evolution patterns (proposal, not tied to a life cycle scale)",
                          "## 8. On what the links rest", "## 9. Certification profiles", "## Document control"])
        self.assertIn("## 5. Archetypes\n\nAn archetype is a pattern written once", text)
        self.assertIn("(rule R9).\n\nNone in this issue.\n\n## 6. Artifact types", text)
        self.assertNotIn("What a family says for every node", text)
        self.assertIn("Note: artifact types on no plate of this issue: X.", text)

    def test_list_of_systems(self):
        text = ab.render_systems(tiny(), "f" * 64)
        self.assertTrue(text.startswith("# Systems\n\n[Catalogue](catalogue.md) · [Method](../METHOD.md)\n\n"
                                        "The systems of S1000D Issue 6 that the atlas covers: an invented list (Chap 1.2). The page of a system lists its sections. "))
        self.assertIn("\n**Studied so far**: 2 sections of 5, in 1 system of 2: [11](11/README.md).\n", text)
        self.assertIn("| System | Name | Listed in | Sections | Studied |\n| --- | --- | --- | --- | --- |\n| [11](11/README.md) | Eleven | Chap 1.2, Table 1 | 3 | 2 |\n"
                      "| [12](12/README.md) | Twelve / Twelve, other kind | Chap 1.2, Tables 2 and 3 | 2 | — |\n\nWhat is carried.\n", text)
        self.assertIn("## Document control\n\n| Field | Value |\n| --- | --- |\n| Document ID | ATLAS-IDX |", text)
        self.assertIn("Nodes with a page: 2. Artifact types on at least one page: 5 of 6. On every page: 5.", text)
        self.assertIn("[links.csv](links.csv)", text)
        self.assertTrue(text.endswith("Generated for T 0.0.1. Nothing here is ratified.\n"))
        a = tiny()
        for n in a["nodes"]:
            for sh in n["shared"]:
                if sh["with"] == "11-20":
                    sh["with"] = "J11-20"
        a["nodes"][1]["code"] = "J11-20"
        a["sns"]["systems"].insert(0, listed("J11", "Eleven, civil", ["J11-20"]))             # the list is shown in the order of the codes, whatever the order of the source
        self.assertEqual(ab.validate(a), [])
        text = ab.render_systems(a, "f" * 64)
        self.assertLess(text.index("| [11](11/README.md) | Eleven | Chap 1.2, Table 1 | 3 | 1 |"), text.index("| [12](12/README.md) |"))
        self.assertLess(text.index("| [12](12/README.md) |"), text.index("| [J11](J11/README.md) | Eleven, civil | Chap 1.2, Table 1 | 1 | 1 |"))
        self.assertIn("**Studied so far**: 2 sections of 6, in 2 systems of 3: [11](11/README.md), [J11](J11/README.md).\n", text)
        a = tiny()
        a["nodes"] = []
        text = ab.render_systems(a, "f" * 64)
        self.assertIn("**Studied so far**: 0 sections of 5, in 0 systems of 2.\n", text)
        self.assertIn("| [11](11/README.md) | Eleven | Chap 1.2, Table 1 | 3 | — |", text)
        self.assertNotIn("Nodes with a page", text)
        a = tiny()
        a["nodes"] = a["nodes"][:1]
        a["nodes"][0]["shared"] = []
        self.assertIn("**Studied so far**: 1 section of 5, in 1 system of 2: [11](11/README.md).\n", ab.render_systems(a, "f" * 64))
        self.assertEqual(ab.Model(tiny()).coverage(), (5, 2, ["11"]))

    def test_page_of_a_system(self):
        text = ab.render_system(tiny(), "11", "f" * 64, CODES, "c" * 64)
        self.assertTrue(text.startswith("# 11 · Eleven\n\n[All systems](../README.md) · [Catalogue](../catalogue.md) · [Method](../../METHOD.md)\n\n## In short\n\n"
                                        "- **Listed** in Chap 1.2, Table 1 of S1000D Issue 6, with 3 sections.\n- **Studied**: 2 of 3.\n"
                                        "- **Status**: proposed. Not ratified, not audited.\n\n## Sections\n\n| Section | Name | Publishes | Needs | Still open |\n"))
        self.assertIn("| [11-10](11-10.md) | First node | 1 information code in 1 family | 5 artifact types, 2 ▲ | 1 open point, 0 questions of its own |\n"
                      "| [11-20](11-20.md) | Second node | 3 information codes in 2 families | 5 artifact types, 2 ▲ | 0 open points, 0 questions of its own |\n"
                      "| 11-90 | *not studied yet* | — | — | — |\n\nThe name of a section that is not studied yet is in the table of the standard. ▲ marks a safety-relevant artifact type. "
                      "A question that an archetype or a family asks once, for all plates, is not counted under Still open.\n", text)
        for absent in ("Left to projects", "these ranges", "Kept unavailable", "## Table"):
            self.assertNotIn(absent, text)
        self.assertIn("## Document control\n\n| Field | Value |\n| --- | --- |\n| Document ID | ATLAS-SNS-11 |", text)
        self.assertNotIn("Artifact codes from the register", text)
        self.assertTrue(text.endswith("Do not edit by hand: change the source and build again. |\n\nNothing here is ratified.\n"))
        other = ab.render_system(tiny(), "12", "f" * 64)
        self.assertTrue(other.startswith("# 12 · Twelve / Twelve, other kind\n"))
        self.assertIn("- **Listed** in Chap 1.2, Tables 2 and 3 of S1000D Issue 6, with 2 sections.\n- **Studied**: 0 of 2.\n", other)
        self.assertIn("## Table 2 · Twelve\n\nThis table of the standard names no section.\n\n## Table 3 · Twelve, other kind\n\nNot studied yet: 12-00, 12-10.\n\n"
                      "One entry of the table covers each of these ranges: 12-20 to 12-40 and 12-60 to 12-70.\n\nLeft to projects by the standard: 12-50.\n\n"
                      "Kept unavailable by the standard: 12-80.\n\nA note on this table.\n\n"
                      "The name of a section that is not studied yet is in the table of the standard.\n\n## Document control\n", other)
        for absent in ("## Sections", "| Section |", "▲"):
            self.assertNotIn(absent, other)                                                    # no table of dashes, and no mark that nothing on the page uses
        a = tiny()                                                                           # a system for which the standard names no section
        a["sns"]["systems"][1]["tables"] = a["sns"]["systems"][1]["tables"][:1]
        self.assertEqual(ab.validate(a), [])
        empty = ab.render_system(a, "12", "f" * 64)
        self.assertIn("- **Listed** in Chap 1.2, Table 2 of S1000D Issue 6, with no section.\n- **Studied**: nothing to study at the level of sections.\n", empty)
        self.assertIn("## Sections\n\nThis table of the standard names no section.\n\n## Document control\n", empty)
        a = tiny()                                                                           # every section studied: nothing waits for a name
        a["sns"]["systems"][0]["tables"][0]["sections"] = ["11-10", "11-20"]
        a["nodes"][0]["shared"] = a["nodes"][0]["shared"][:1]
        self.assertEqual(ab.validate(a), [])
        full = ab.render_system(a, "11", "f" * 64)
        self.assertIn("- **Studied**: 2 of 2.\n", full)
        self.assertIn("0 questions of its own |\n\n▲ marks a safety-relevant artifact type. A question that an archetype or a family asks once, for all plates, is not counted under Still open.\n\n## Document control\n", full)
        self.assertNotIn("not studied yet", full)
        self.assertIn("| Document ID | ATLAS-SNS-12 |", other)
        a = tiny()
        a["sns"]["systems"][1]["tables"][1]["ranges"].append("12-90")
        a["sns"]["systems"][1]["tables"][1]["project"].append("12-91 to 12-95")
        self.assertIn("these ranges: 12-20 to 12-40 and 12-60 to 12-70; 12-90.\n\nLeft to projects by the standard: 12-50; 12-91 to 12-95.\n", ab.render_system(a, "12", "f" * 64))
        a = tiny()                                                                           # a section that was read and has no plate says why
        a["without_plate"] = [{"code": "11-90", "why": "A reason | with a bar."}]
        self.assertEqual(ab.validate(a), [])
        page = ab.render_system(a, "11", "f" * 64)
        self.assertIn("| 11-90 | *read, no page yet* | — | — | A reason \\| with a bar. |\n\n▲ marks a safety-relevant artifact type. A question that an archetype or a family asks once, for all plates, is not counted under Still open.\n\n## Document control", page)
        self.assertNotIn("The name of a section that is not studied yet", page)             # the section that was read does not wait for a name
        b = tiny()                                                                           # the sentence counts every table of the system, not the last one
        b["sns"]["systems"][1]["tables"].reverse()
        self.assertEqual(ab.validate(b), [])
        self.assertIn("This table of the standard names no section.\n\nThe name of a section that is not studied yet is in the table of the standard.\n\n## Document control",
                      ab.render_system(b, "12", "f" * 64))
        a["nodes"] = []                                                                      # a section that was read keeps the table even where no section has a page
        text = ab.render_system(a, "11", "f" * 64)
        self.assertIn("| 11-10 | *not studied yet* | — | — | — |\n| 11-20 | *not studied yet* | — | — | — |\n| 11-90 | *read, no page yet* | — | — | A reason \\| with a bar. |\n\n"
                      "The name of a section that is not studied yet is in the table of the standard.\n\n## Document control", text)
        a = tiny()                                                                           # a plate belongs to the table that it names
        a["sns"]["systems"][0]["tables"].append({"ref": "Chap 1.2, Table 9", "name": "Eleven, other kind", "sections": ["11-10"], "ranges": [], "project": [], "reserved": [], "note": ""})
        self.assertEqual(ab.validate(a), [])
        text = ab.render_system(a, "11", "f" * 64)
        self.assertIn("## Table 9 · Eleven, other kind\n\nNot studied yet: 11-10.\n", text)
        self.assertIn("## Table 1 · Eleven\n\n| Section | Name | Publishes | Needs | Still open |\n| --- | --- | --- | --- | --- |\n| [11-10](11-10.md) | First node |", text)
        self.assertIn("- **Listed** in Chap 1.2, Tables 1 and 9 of S1000D Issue 6, with 3 sections.\n- **Studied**: 2 of 3.", text)
        self.assertEqual(ab.Model(a).coverage(), (5, 2, ["11"]))
        self.assertIn("| [11](11/README.md) | Eleven / Eleven, other kind | Chap 1.2, Tables 1 and 9 | 3 | 2 |", ab.render_systems(a, "f" * 64))
        self.assertEqual(ab.refs_text([{"ref": "Chap 1.2, Table 1"}]), "Chap 1.2, Table 1")
        self.assertEqual(ab.refs_text([{"ref": "Chap 1.2, Table 1"}, {"ref": "Chap 3, Table 4"}]), "Chap 1.2, Table 1; Chap 3, Table 4")
        self.assertEqual(ab.refs_text([{"ref": "Chap 1.2, Table 1"}, {"ref": "Chap 1.2, Table 2"}, {"ref": "Chap 1.2, Table 5"}]), "Chap 1.2, Tables 1, 2 and 5")
        self.assertEqual(ab.system_names({"tables": [{"name": "One"}, {"name": "One"}, {"name": "Two"}]}), "One / Two")

    def test_summary_at_the_top_of_a_page(self):
        text = ab.render_plate(tiny(), "11-10", "f" * 64, CODES, "c" * 64)
        top = text[text.index("## In short"):text.index("## 1. The node")]
        self.assertIn("- **Publishes** 1 information code in 1 family: 040.", top)
        self.assertIn("- **Needs** 5 artifact types, 2 of them safety-relevant (▲).", top)
        self.assertIn("- **Waits for** 1 gate, the states that must be reached before publication:\n  - ▲ Name E (AP001 E): s2\n", top)
        self.assertIn("- **Archetype**: none. The plate itself places 2 of 2 families.\n", top)
        self.assertIn("- **Open**: 1 open point, 0 questions of its own.\n", top)
        self.assertIn("- **Status**: proposed. Not ratified, not audited.", top)
        self.assertLess(text.index("## In short"), text.index("**Safety First.**"))
        self.assertIn("A lower-case letter marks a need or a gate that this plate adds to the common rules.", text)
        plain = ab.render_plate(tiny(), "11-10", "f" * 64)
        self.assertIn("  - ▲ Name E (E): s2\n", plain)
        other = ab.render_plate(tiny(), "11-20", "f" * 64)
        self.assertIn("  - Name D (D): s2\n", other)                                     # a gate on an artifact that is not safety-relevant carries no mark
        self.assertIn("- **Needs** 5 artifact types, 2 of them safety-relevant (▲).", other)
        self.assertIn("- **Waits for** 2 gates, the states that must be reached before publication:\n", other)
        a = tiny()
        a["families"][1]["info_codes"].append("040")                                     # one code in two families: counted once
        a["nodes"][1]["families"][1]["info_codes"].append("040")
        if ab.validate(a) == []:
            self.assertIn("- **Publishes** 3 information codes in 2 families: 040, 041, 520.", ab.render_plate(a, "11-20", "f" * 64))
            self.assertIn("| [11-20](11-20.md) | Second node | 3 information codes in 2 families |", ab.render_system(a, "11", "f" * 64))
        else:
            self.skipTest("the source does not accept one code in two families of a node: " + "; ".join(ab.validate(a))[:200])
        second = ab.render_plate(tiny(), "11-20", "f" * 64)
        self.assertIn("- **Publishes** 3 information codes in 2 families: 040, 041, 520.", second)
        self.assertIn("- **Open**: 0 open points, 0 questions of its own.", second)
        a = tiny()
        a["nodes"][0]["undecided"] = [{"family": "F1", "question": "Which?"}]
        a["nodes"][0]["families"] = []
        a["nodes"][0]["adds"] = []
        a["nodes"][0]["shared"] = []
        a["nodes"][1]["shared"] = []
        empty = ab.render_plate(a, "11-10", "f" * 64)
        self.assertIn("- **Publishes** nothing in this issue: every family is not applicable or undecided here.", empty)
        self.assertNotIn("**Needs**", empty)
        self.assertNotIn("**Waits for**", empty)
        self.assertIn("| [11-10](11-10.md) | First node | nothing yet | — | 1 open point, 1 question of its own |", ab.render_system(a, "11", "f" * 64))
        self.assertIn("Nodes with a page: 2. Artifact types on at least one page: 5 of 6. On every page: 0.", ab.render_systems(a, "f" * 64))
        a = tiny()
        a["families"][1]["gates"].append({"artifact": "E", "state": "s2", "basis": "PROFILE", "ref": "approval", "note": ""})   # the gate of the first family again
        self.assertEqual(ab.validate(a), [])
        twice = ab.render_plate(a, "11-20", "f" * 64)
        self.assertIn("- **Waits for** 2 gates, the states that must be reached before publication:\n  - ▲ Name E (E): s2\n  - Name D (D): s2\n- **Archetype**: none. The plate itself places 2 of 2 families.\n- **Open**", twice)
        a["families"][1]["gates"][-1]["state"] = "s1"                                       # another state of the same artifact is another line
        self.assertEqual(ab.validate(a), [])
        self.assertIn("- **Waits for** 3 gates, the states that must be reached before publication:\n  - ▲ Name E (E): s2\n  - Name D (D): s2\n  - ▲ Name E (E): s1\n", ab.render_plate(a, "11-20", "f" * 64))
        self.assertIn("- **Open**: 1 open point, 1 question of its own.", empty)

    def test_a_family_stands_at_the_node_on_the_pages_of_its_home_system(self):
        self.assertEqual([ab.home_of(f, c) for f in ({"home": "05"}, {"home": "node"}, {}) for c in ("05-10", "55-20", "J05-10")],
                         ["node", "05", "05", "node", "node", "node", "node", "node", "node"])
        self.assertEqual((ab.system_of("05-10"), ab.system_of("J23-00"), ab.page_of("05-10"), ab.page_of("J23-00")), ("05", "J23", "05/05-10.md", "J23/J23-00.md"))
        a = tiny()
        for n in a["nodes"]:
            for sh in n["shared"]:
                sh["with"] = "05-" + sh["with"][3:]
            n["code"] = "05-" + n["code"][3:]
        a["sns"]["systems"].append(listed("05", "Five", ["05-10", "05-20", "05-90"]))
        self.assertEqual(ab.validate(a), [])
        text = ab.render_plate(a, "05-20", "f" * 64)
        self.assertIn("| F2 | Second family | 520† | on the bench | the node | Chap 2 |", text)       # system 05 is the home of this family
        self.assertIn("| F2 | Second family | 520 | generic system 05 | Chap 2 |", ab.render_catalogue(a, "f" * 64))   # the catalogue speaks of the family, not of a node

    def test_flat_table(self):
        rows = ab.flat_rows(tiny())
        self.assertEqual(len(rows), 9)
        self.assertEqual(rows[3], {"node": "11-10", "family": "F1", "info_codes": "040", "where": "A", "artifact": "D", "artifact_name": "Name D", "kind": "test",
                                   "safety": "no", "role": "need", "gate_state": "", "origin": "plate", "basis": "PRACTICE", "reference": "", "note": "Because."})
        self.assertTrue(ab.render_csv(tiny()).startswith("node,family,info_codes,where,artifact,"))

    def test_pipe_in_text_is_escaped(self):
        a = tiny()
        a["nodes"][0]["shared"][0]["why"] = "a|b"
        self.assertIn("a\\|b", ab.render_plate(a, "11-10", "f" * 64))

    def test_outputs_are_named_and_stable(self):
        files = ab.outputs(tiny(), "f" * 64)
        self.assertEqual(list(files), FILES)
        self.assertEqual(files, ab.outputs(tiny(), "f" * 64))
        self.assertEqual(files, {"README.md": ab.render_systems(tiny(), "f" * 64), "catalogue.md": ab.render_catalogue(tiny(), "f" * 64),
                                 "links.csv": ab.render_csv(tiny()), "11/11-10.md": ab.render_plate(tiny(), "11-10", "f" * 64),
                                 "11/11-20.md": ab.render_plate(tiny(), "11-20", "f" * 64),
                                 "11/README.md": ab.render_system(tiny(), "11", "f" * 64), "12/README.md": ab.render_system(tiny(), "12", "f" * 64)})
        coded = ab.outputs(tiny(), "f" * 64, CODES, "c" * 64)
        self.assertEqual(coded["README.md"], ab.render_systems(tiny(), "f" * 64, CODES, "c" * 64))
        self.assertEqual(coded["12/README.md"], ab.render_system(tiny(), "12", "f" * 64, CODES, "c" * 64))
        self.assertNotIn("Artifact codes from the register", coded["12/README.md"])           # the page of a system names its content, not the issue it stands in
        self.assertIn("Artifact codes from the register of ATLAS-ART-001", coded["README.md"])
        self.assertIn(",AN001,", coded["links.csv"])


CODES = {"A": "RQ001", "B": "DF001", "C": "AN001", "D": "TS001", "E": "AP001", "X": "TS002"}


class WithCodes(unittest.TestCase):
    def test_without_a_register_nothing_changes(self):
        self.assertEqual(ab.outputs(tiny(), "s" * 64), ab.outputs(tiny(), "s" * 64, None, ""))
        self.assertNotIn("RQ001", "".join(ab.outputs(tiny(), "s" * 64).values()))

    def test_plate_shows_the_code_in_front_of_the_identifier(self):
        text = ab.render_plate(tiny(), "11-10", "s" * 64, CODES, "c" * 64)
        self.assertNotIn("Artifact codes from the register", text)                         # the register is named in the list of systems and in the catalogue
        self.assertIn("ATLAS-ART-001 (SHA-256 cccccccccccccccc…).", ab.render_systems(tiny(), "s" * 64, CODES, "c" * 64))
        self.assertIn("| ▲ AN001 C | Name C |", text)
        self.assertIn("| DF001 B | Name B | N |", text)                                    # the table of families against artifacts
        self.assertIn("| ▲ AN001 C | Name C | N |", text)
        self.assertIn("| ▲ AN001 C | Name C | analysis | Make C | DF001, TS001 | EV1 |", text)      # needs written as codes
        self.assertIn('B["DF001 B"]', text)
        self.assertIn('D["TS001 D *"]', text)                                              # an artifact that the plate adds
        self.assertIn("| TS001 D | Name D | F1 | Because. | PRACTICE |", text)             # the table of additions
        self.assertIn("| AN001 C | [11-20](../11/11-20.md) | yes | Same analysis. |", text)   # shared with another node
        self.assertIn("| AP001 E | any | any | Para 1 | Title | content |", text)          # entry of a certification profile
        plain = ab.render_plate(tiny(), "11-10", "s" * 64)
        self.assertIn("| ▲ C | Name C | analysis | Make C | B, D | EV1 |", plain)
        self.assertNotIn("Artifact codes from the register", plain)

    def test_index_and_links_carry_the_codes(self):
        index = ab.render_catalogue(tiny(), "s" * 64, CODES, "c" * 64)
        self.assertIn("| ▲ AN001 C | analysis | Name C | Make C | DF001 | TS001 | EV1 |", index)
        self.assertIn("| TS002 X | test | Name X | Make X | RQ001 | — | EV1 |", index)
        self.assertIn("| DF001 B | Name B | need | PRACTICE |", index)
        self.assertIn("| TS001 D | Name D | gate: s2 | PRACTICE |", index)
        self.assertIn("| AP001 E | any | any | Para 1 | Title | content |", index)
        self.assertIn("Artifact codes from the register of ATLAS-ART-001 (SHA-256 cccccccccccccccc…).", index)
        rows = list(csv.DictReader(io.StringIO(ab.render_csv(tiny(), CODES))))
        self.assertEqual(list(rows[0])[:6], ["node", "family", "info_codes", "where", "artifact", "artifact_code"])
        self.assertEqual({r["artifact"]: r["artifact_code"] for r in rows}, {k: v for k, v in CODES.items() if k in {r["artifact"] for r in rows}})
        self.assertEqual(len(rows), len(list(csv.DictReader(io.StringIO(ab.render_csv(tiny()))))))

    def test_register_is_read_for_the_codes_in_use(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "reg.csv")
            with open(path, "w", encoding="utf-8-sig", newline="") as f:
                f.write("code,class,type_id,status,title\r\nRQ001,RQ,A,proposed,x\r\nDF001,DF,B,defined,y\r\nDF002,DF,OLD,withdrawn,z\r\nAN001,AN,C,superseded,w\r\n")
            self.assertEqual(ab.read_artifact_codes(path), {"A": "RQ001", "B": "DF001"})
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write("code,type,status\nRQ001,A,proposed\n")
            with self.assertRaisesRegex(ValueError, "columns code, type_id and status"):
                ab.read_artifact_codes(path)

    def test_lists_of_information_codes(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "codes.csv")
            with open(path, "w", encoding="utf-8-sig", newline="") as f:
                f.write("issue,code,title,status\r\n6, 040 ,T, defined \r\n6,912,U,\"defined, not for new projects\"\r\n6,C00,V,defined\r\n6,04z,W,defined\r\n6,Total,X,defined\r\n\r\n")
            self.assertEqual(ab.read_codes(path), {"040": "defined", "912": "defined, not for new projects", "C00": "defined"})
            with open(path, "w", encoding="utf-8-sig", newline="") as f:
                f.write("code,status\n040,defined\n")
            self.assertEqual(ab.read_codes(path), {"040": "defined"})
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write("040\n\n041,some title\nnot a code\nabc\n")
            self.assertEqual(ab.read_codes(path), {"040": "", "041": ""})
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write("")
            self.assertEqual(ab.read_codes(path), {})


class Canonical(unittest.TestCase):
    def test_layout_round_trips_and_is_stable(self):
        text = ab.canonical(tiny())
        self.assertEqual(json.loads(text), tiny())
        self.assertEqual(ab.canonical(json.loads(text)), text)
        self.assertTrue(text.endswith("}\n"))

    def test_short_values_stay_on_one_line(self):
        self.assertEqual(ab.dumps({"a": [1, 2]}), '{"a": [1, 2]}')
        self.assertEqual(ab.dumps({"a": [1, 2]}, width=5), '{\n "a": [\n  1,\n  2\n ]\n}')
        self.assertEqual(ab.dumps({"a": [1, 2]}, width=6), '{\n "a": [\n  1,\n  2\n ]\n}')
        self.assertEqual(ab.dumps([], width=1), "[]")


class Queries(unittest.TestCase):
    def test_queries(self):
        a = tiny()
        self.assertEqual(ab.query(a, "node", "11-10")[0], "11-10 First node: 5 artifact types for 1 families")
        self.assertIn("  C           Name C  <- F1", ab.query(a, "node", "11-10"))
        self.assertEqual(ab.query(a, "order", "11-10")[2], "   3. D           Make D")
        art_lines = ab.query(a, "artifact", "C")
        self.assertEqual(art_lines[0], "C Name C (analysis, safety-relevant)")
        self.assertIn("  needs: B; if present: D", art_lines)
        self.assertIn("  families that need it by rule: F1", art_lines)
        self.assertIn("  plates: 11-10, 11-20", art_lines)
        a["without_plate"] = [{"code": "11-90", "why": "A reason."}]
        self.assertEqual(ab.query(a, "system", "11"), ["11 Eleven (Chap 1.2, Table 1): 3 sections, 2 studied", "  11-10  First node", "  11-20  Second node", "  11-90  read, no page yet"])
        fam = ab.query(a, "family", "F2")
        self.assertIn("  plate 11-10: not applicable", fam)
        self.assertIn("  plate 11-20: applied", fam)
        self.assertIn("  gate D           s2 (PRACTICE)", fam)
        self.assertEqual(len(ab.query(a, "shared", None)), 3)
        a["nodes"][0]["not_applicable"] = []
        a["nodes"][0]["undecided"] = [{"family": "F2", "question": "Why?"}]
        self.assertIn("  plate 11-10: undecided", ab.query(a, "family", "F2"))


class CommandLine(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="atlas_test_")
        self.dir = self._tmp.name
        self.src = os.path.join(self.dir, "atlas.json")
        self.write(tiny())

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, atlas, canonical=True):
        with open(self.src, "w", encoding="utf-8", newline="\n") as f:
            f.write(ab.canonical(atlas) if canonical else json.dumps(atlas, indent=3))

    def run_tool(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ab.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_check(self):
        code, out, _ = self.run_tool("check", self.src)
        self.assertEqual(code, 0)
        self.assertIn("check: no finding (6 artifact types, 2 families, 0 archetypes, 2 plates)", out)
        self.assertIn("note: artifact types on no plate of this issue: X", out)
        bad = tiny()
        bad["nodes"][1]["shared"] = []
        self.write(bad)
        code, out, _ = self.run_tool("check", self.src)
        self.assertEqual(code, 1)
        self.assertIn("V08 node 11-10", out)

    def test_check_with_a_list_of_codes(self):
        lst = os.path.join(self.dir, "codes.csv")
        with open(lst, "w", encoding="utf-8") as f:
            f.write("code,title\n040,x\n041,y\nnot a code,z\n")
        code, out, _ = self.run_tool("check", self.src, "--info-codes", lst)
        self.assertEqual(code, 1)
        self.assertIn("information code 520 is not in the list given", out)
        with open(lst, "a", encoding="utf-8") as f:
            f.write("520,w\n")
        code, out, _ = self.run_tool("check", self.src, "--info-codes", lst)
        self.assertEqual(code, 0)
        self.assertIn("checked against 3 codes", out)
        self.assertEqual(self.run_tool("check", self.src, "--info-codes", os.path.join(self.dir, "none.csv"))[0], 2)

    def register(self, text="code,type_id,status\nRQ001,A,proposed\nDF001,B,proposed\nAN001,C,proposed\nTS001,D,proposed\nAP001,E,proposed\nTS002,X,proposed\n"):
        path = os.path.join(self.dir, "register.csv")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        return path

    def test_generated_files_with_artifact_codes(self):
        reg, out = self.register(), os.path.join(self.dir, "gen")
        code, text, _ = self.run_tool("apply", self.src, "--codes", reg, "--out", out)
        self.assertEqual(code, 0)
        with open(os.path.join(out, "11", "11-10.md"), encoding="utf-8") as f:
            plate = f.read()
        self.assertIn("| DF001 B | Name B |", plate)
        with open(reg, "rb") as f, open(os.path.join(out, "README.md"), encoding="utf-8") as index:
            self.assertIn(f"Artifact codes from the register of ATLAS-ART-001 (SHA-256 {ab.sha(f.read())[:16]}…).", index.read())
        with open(os.path.join(out, "catalogue.md"), encoding="utf-8") as f:
            self.assertIn("| TS002 X | test | Name X | Make X | RQ001 | — | EV1 |", f.read())
        with open(os.path.join(out, "links.csv"), encoding="utf-8") as f:
            self.assertIn(",artifact,artifact_code,", f.readline())
        self.assertEqual(self.run_tool("verify", self.src, "--codes", reg, "--out", out)[0], 0)
        code, text, _ = self.run_tool("verify", self.src, "--out", out)            # the same source without the register
        self.assertEqual(code, 1)
        self.assertIn("differs", text)
        code, text, _ = self.run_tool("plan", self.src, "--codes", reg)
        self.assertEqual(code, 0)

    def test_a_type_without_a_code_stops_the_generation(self):
        reg = self.register("code,type_id,status\nRQ001,A,proposed\nDF001,B,withdrawn\n")
        code, text, _ = self.run_tool("apply", self.src, "--codes", reg, "--out", os.path.join(self.dir, "gen"))
        self.assertEqual(code, 1)
        self.assertIn("artifact types without a code in the register given: B, C, D, E, X", text)
        self.assertFalse(os.path.exists(os.path.join(self.dir, "gen")))
        code, _, err = self.run_tool("plan", self.src, "--codes", os.path.join(self.dir, "none.csv"))
        self.assertEqual(code, 2)
        self.assertIn("cannot read the register of artifact codes", err)
        code, _, err = self.run_tool("plan", self.src, "--codes", self.register("a,b\n1,2\n"))
        self.assertEqual(code, 2)
        self.assertIn("columns code, type_id and status", err)

    def test_check_with_statuses_of_information_codes(self):
        lst = os.path.join(self.dir, "codes.csv")
        with open(lst, "w", encoding="utf-8") as f:
            f.write("code,status\n040,defined\n041,defined\n520,not available\n")
        code, out, _ = self.run_tool("check", self.src, "--info-codes", lst)
        self.assertEqual(code, 1)
        self.assertIn("V13 family F2: information code 520 has the status 'not available' in the list given", out)

    def test_plan_writes_nothing_and_apply_then_verify(self):
        before = sorted(os.listdir(self.dir))
        code, out, _ = self.run_tool("plan", self.src)
        self.assertEqual(code, 0)
        self.assertIn("7 files, nothing written", out)
        self.assertIn("11/11-10.md", out)
        self.assertEqual(sorted(os.listdir(self.dir)), before)
        target = os.path.join(self.dir, "gen")
        code, out, _ = self.run_tool("apply", self.src, "--out", target)
        self.assertEqual((code, ab.existing(target)), (0, FILES))
        code, out, _ = self.run_tool("verify", self.src, "--out", target)
        self.assertEqual(code, 0)
        self.assertIn("verify: 7 files equal", out)
        with open(self.src, "rb") as f:
            source_sha = ab.sha(f.read())
        with open(os.path.join(target, "11", "11-10.md"), "rb") as f:
            self.assertEqual(f.read().decode("utf-8"), ab.outputs(tiny(), source_sha)["11/11-10.md"])
        code, _, err = self.run_tool("apply", self.src, "--out", target)
        self.assertEqual(code, 2)
        self.assertIn("is not empty: nothing written", err)

    def test_apply_with_replace_writes_over_its_own_files_and_deletes_nothing(self):
        target = os.path.join(self.dir, "gen")
        self.assertEqual(self.run_tool("apply", self.src, "--out", target)[0], 0)
        with open(os.path.join(target, "11", "11-10.md"), "a", encoding="utf-8") as f:
            f.write("edited by hand\n")
        os.makedirs(os.path.join(target, "99"))
        with open(os.path.join(target, "99", "old.md"), "w", encoding="utf-8") as f:
            f.write("a page that the source no longer generates\n")
        self.assertEqual(self.run_tool("verify", self.src, "--out", target)[0], 1)
        code, out, _ = self.run_tool("apply", self.src, "--out", target, "--replace")
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines(), [f"applied: 7 files written to {target}", "99/old.md: not generated by this source, left in place"])
        self.assertTrue(os.path.isfile(os.path.join(target, "99", "old.md")))
        code, out, _ = self.run_tool("verify", self.src, "--out", target)
        self.assertEqual((code, out.splitlines()), (1, ["99/old.md: not generated by this source"]))
        os.remove(os.path.join(target, "99", "old.md"))
        os.rmdir(os.path.join(target, "99"))
        self.assertEqual(self.run_tool("verify", self.src, "--out", target)[0], 0)

    def test_apply_with_replace_does_not_write_over_a_file_of_another_origin(self):
        target = os.path.join(self.dir, "root")
        os.makedirs(target)
        with open(os.path.join(target, "README.md"), "w", encoding="utf-8") as f:
            f.write("# Written by hand\n")
        code, out, err = self.run_tool("apply", self.src, "--out", target, "--replace")
        self.assertEqual((code, out), (2, ""))
        self.assertEqual(err.strip(), "README.md: in the way and not written by this tool: nothing written")
        self.assertEqual(ab.existing(target), ["README.md"])
        with open(os.path.join(target, "README.md"), encoding="utf-8") as f:
            self.assertEqual(f.read(), "# Written by hand\n")
        os.remove(os.path.join(target, "README.md"))
        os.makedirs(os.path.join(target, "links.csv"))                 # a folder where a file would go
        code, _, err = self.run_tool("apply", self.src, "--out", target, "--replace")
        self.assertEqual(code, 2)
        self.assertIn("links.csv: in the way and not written by this tool", err)
        os.rmdir(os.path.join(target, "links.csv"))
        with open(os.path.join(target, "links.csv"), "w", encoding="utf-8") as f:
            f.write("a,b\n1,2\n")
        self.assertEqual(self.run_tool("apply", self.src, "--out", target, "--replace")[0], 2)
        self.assertEqual(ab.existing(target), ["links.csv"])
        with open(os.path.join(target, "links.csv"), "wb") as f:
            f.write(b"\xff\xfe")
        self.assertEqual(self.run_tool("apply", self.src, "--out", target, "--replace")[0], 2)

    def test_verify_sees_a_changed_a_missing_and_a_foreign_file(self):
        target = os.path.join(self.dir, "gen")
        self.run_tool("apply", self.src, "--out", target)
        with open(os.path.join(target, "links.csv"), "a", encoding="utf-8") as f:
            f.write("x\n")
        os.replace(os.path.join(target, "catalogue.md"), os.path.join(target, "other.md"))
        os.replace(os.path.join(target, "11", "11-20.md"), os.path.join(target, "11", "11-21.md"))
        code, out, _ = self.run_tool("verify", self.src, "--out", target)
        self.assertEqual(code, 1)
        self.assertEqual(out.splitlines(), ["11/11-20.md: missing", "catalogue.md: missing", "links.csv: differs",
                                            "11/11-21.md: not generated by this source", "other.md: not generated by this source"])

    def test_nothing_is_generated_from_a_source_with_findings(self):
        bad = tiny()
        bad["families"][1]["safety_note"] = ""
        self.write(bad)
        target = os.path.join(self.dir, "gen")
        for command in (("plan",), ("apply", "--out", target), ("stats",), ("query", "shared")):
            code, out, _ = self.run_tool(command[0], self.src, *command[1:])
            self.assertEqual(code, 1, command)
            self.assertIn("V06 family F2", out)
        self.assertFalse(os.path.exists(target))

    def test_stats_and_queries(self):
        code, out, _ = self.run_tool("stats", self.src)
        self.assertEqual(code, 0)
        self.assertIn("11-10: links from rules 3, added by the plate 1, evidence only 0, share from rules 75.0%; artifact types 5, through the rules alone 4", out)
        self.assertEqual(out.splitlines()[-2:], ["coverage: 2 sections of 5 studied, in 1 system of 2; read without a page: 0",
                                                 "families placed on the plates: 4; by the plates themselves 4, by archetypes 0, by the families 0"])
        self.assertEqual(self.run_tool("query", self.src, "node", "11-10")[0], 0)
        code, out, _ = self.run_tool("query", self.src, "system", "12")
        self.assertEqual((code, out.splitlines()), (0, ["12 Twelve (Chap 1.2, Table 2): 0 sections, 0 studied", "12 Twelve, other kind (Chap 1.2, Table 3): 2 sections, 0 studied",
                                                        "  12-00  not studied yet", "  12-10  not studied yet"]))
        code, out, _ = self.run_tool("query", self.src, "system", "11")
        self.assertEqual((code, out.splitlines()), (0, ["11 Eleven (Chap 1.2, Table 1): 3 sections, 2 studied", "  11-10  First node", "  11-20  Second node", "  11-90  not studied yet"]))
        self.assertEqual(self.run_tool("query", self.src, "system", "99")[0], 2)
        a = tiny()
        a["without_plate"] = [{"code": "11-90", "why": "A reason."}]
        self.write(a)
        self.assertEqual(self.run_tool("stats", self.src)[1].splitlines()[-2], "coverage: 2 sections of 5 studied, in 1 system of 2; read without a page: 1")
        self.write(tiny())
        code, _, err = self.run_tool("query", self.src, "system")
        self.assertEqual((code, err.strip()), (2, "query needs: node CODE | system CODE | artifact ID | family ID | archetype ID | order CODE | shared"))
        self.assertEqual(self.run_tool("query", self.src, "shared")[0], 0)
        self.assertEqual(self.run_tool("query", self.src, "node")[0], 2)
        self.assertEqual(self.run_tool("query", self.src, "node", "00-00")[0], 2)
        self.assertEqual(self.run_tool("query", self.src, "colour", "x")[0], 2)

    def test_fmt(self):
        self.write(tiny(), canonical=False)
        code, out, _ = self.run_tool("fmt", self.src)
        self.assertEqual((code, out), (0, ab.canonical(tiny())))
        self.assertEqual(self.run_tool("fmt", self.src, "--write")[1], "source rewritten in canonical layout\n")
        with open(self.src, encoding="utf-8") as f:
            self.assertEqual(f.read(), ab.canonical(tiny()))
        self.assertEqual(self.run_tool("fmt", self.src, "--write")[1], "source already in canonical layout\n")

    def test_wrong_calls(self):
        self.assertEqual(self.run_tool("check", os.path.join(self.dir, "none.json"))[0], 2)
        self.assertEqual(self.run_tool("dance", self.src)[0], 2)
        self.assertEqual(self.run_tool("apply", self.src)[0], 2)
        with open(self.src, "w", encoding="utf-8") as f:
            f.write("{not json")
        self.assertEqual(self.run_tool("check", self.src)[0], 2)


def patterned():
    """The invented atlas with a third family that states a default, and one archetype that both plates follow."""
    a = tiny()
    a["method_rules"].append({"id": "R9", "name": "Written once", "text": "Once."})
    a["families"].append({"id": "F3", "name": "Third family", "info_codes": ["520"], "home": "node",
                          "s1000d": {"information_set": "Chap 3", "schema": "three", "codes_named_there": ["520"]},
                          "needs": [{"artifact": "B", "basis": "PRACTICE", "ref": "", "note": ""}],
                          "gates": [{"artifact": "D", "state": "s2", "basis": "PRACTICE", "ref": "", "note": ""}], "safety_note": "Nothing here bears on safety.",
                          "default": {"undecided": "A question for every node?"}})
    a["archetypes"] = [{"id": "ARC-ONE", "name": "First kind", "what": "A kind of section.", "drawn_from": "11-20",
                        "families": [{"family": "F1", "where": "A", "info_codes": ["040", "041"]}],
                        "not_applicable": [{"family": "F2", "why": "Not for this kind."}]}]
    one, two = a["nodes"]
    one["archetype"] = two["archetype"] = "ARC-ONE"
    del one["not_applicable"], one["undecided"]                       # F2 comes from the archetype, F3 from the family
    two["families"] = [{"family": "F2", "where": "C", "info_codes": ["520"]}]
    del two["not_applicable"], two["undecided"]
    return a


class Archetypes(unittest.TestCase):
    def test_the_invented_atlas_with_an_archetype_has_no_finding(self):
        self.assertEqual(ab.validate(patterned()), [])

    def test_a_plate_is_written_out_in_full(self):
        src = patterned()
        res = ab.resolve(src)
        one, two = res["nodes"]
        self.assertEqual(one["families"], [{"family": "F1", "where": "A", "info_codes": ["040"], "origin": "plate"}])        # the plate's own statement counts first
        self.assertEqual(one["not_applicable"], [{"family": "F2", "why": "Not for this kind.", "origin": "archetype"}])
        self.assertEqual(one["undecided"], [{"family": "F3", "question": "A question for every node?", "origin": "family"}])
        self.assertEqual(two["families"], [{"family": "F1", "where": "A", "info_codes": ["040", "041"], "origin": "archetype"},
                                           {"family": "F2", "where": "C", "info_codes": ["520"], "origin": "plate"}])       # in the order of the families
        self.assertEqual((two["not_applicable"], [r["family"] for r in two["undecided"]]), ([], ["F3"]))
        self.assertEqual(src, patterned())                                # the source itself is left as it was
        self.assertIs(ab.resolve(res), res)                               # a resolved source is not resolved again
        self.assertNotIn("origin", json.dumps(src))
        with self.assertRaises(ValueError):
            ab.validate(res)                                              # the check reads the source as it is written
        odd = patterned()
        odd["nodes"][1]["not_applicable"] = [{"family": "F9", "why": "Unknown."}]
        self.assertEqual(ab.resolve(odd)["nodes"][1]["not_applicable"][-1], {"family": "F9", "why": "Unknown.", "origin": "plate"})    # an unknown family stays to be named
        twice = patterned()
        twice["nodes"][0]["not_applicable"] = [{"family": "F1", "why": "Said second."}]
        self.assertEqual(ab.resolve(twice)["nodes"][0]["families"][0]["info_codes"], ["040"])      # of two statements about a family the first is used
        self.assertEqual(find(twice, "V07 node 11-10: family F1 appears more than once"), ["V07 node 11-10: family F1 appears more than once"])

    def test_what_a_plate_inherits_counts_everywhere(self):
        a = patterned()
        a["nodes"][0]["families"] = []                                    # both plates now take F1 from the archetype
        a["nodes"][0]["adds"] = []
        self.assertEqual(ab.validate(a), [])
        self.assertEqual(ab.notes(a), ["artifact types on no plate of this issue: X"])
        self.assertIn("Nodes with a page: 2. Artifact types on at least one page: 5 of 6. On every page: 4.\n", ab.render_systems(a, "f" * 64))
        self.assertIn("11-10,F1,040 041,A,B,", ab.render_csv(a))
        self.assertEqual(ab.query(a, "node", "11-10")[0], "11-10 First node: 4 artifact types for 1 families")
        self.assertIn("| rule | 2 | 2 | 4 | 8 |\n", ab.render_catalogue(a, "f" * 64))        # the catalogue counts the links of the plates as they stand in full

    def test_the_archetype_counts_before_the_family(self):
        a = patterned()
        a["archetypes"][0]["undecided"] = [{"family": "F3", "question": "A question of this kind?"}]
        self.assertEqual(ab.validate(a), [])
        self.assertEqual(ab.resolve(a)["nodes"][0]["undecided"], [{"family": "F3", "question": "A question of this kind?", "origin": "archetype"}])
        a["nodes"][0]["not_applicable"] = [{"family": "F3", "why": "Not at this node."}]
        self.assertEqual(ab.validate(a), [])
        one = ab.resolve(a)["nodes"][0]
        self.assertEqual((one["undecided"], one["not_applicable"][1]), ([], {"family": "F3", "why": "Not at this node.", "origin": "plate"}))

    def test_each_plate_takes_its_own_archetype(self):
        a = patterned()
        a["archetypes"].insert(0, {"id": "ARC-TWO", "name": "Second kind", "what": "Another kind.", "not_applicable": [{"family": "F1", "why": "Not for the second kind."}]})
        a["nodes"][1]["archetype"] = "ARC-TWO"
        a["nodes"][0]["shared"], a["nodes"][1]["shared"] = a["nodes"][0]["shared"][1:], []      # the second plate no longer holds the shared analysis
        self.assertEqual(ab.validate(a), [])
        one, two = ab.resolve(a)["nodes"]
        self.assertEqual(([r["family"] for r in one["families"]], one["not_applicable"][0]["why"]), (["F1"], "Not for this kind."))
        self.assertEqual(([r["family"] for r in two["families"]], two["not_applicable"]), (["F2"], [{"family": "F1", "why": "Not for the second kind.", "origin": "archetype"}]))
        self.assertEqual(ab.Model(ab.resolve(a)).followers("ARC-TWO"), ["11-20"])
        text = ab.render_catalogue(a, "f" * 64)
        self.assertLess(text.index("### ARC-TWO"), text.index("### ARC-ONE"))                # in the order of the source
        self.assertIn("### ARC-TWO\n\n**Second kind.** Another kind.\n\nFollowed by: [11-20](11/11-20.md).\n", text)

    def test_a_default_of_a_family(self):
        self.assertEqual(ab.family_default({"id": "F", "default": {"not_applicable": "Why."}}), ("not_applicable", {"family": "F", "why": "Why."}))
        self.assertEqual(ab.family_default({"id": "F", "default": {"undecided": "What?"}}), ("undecided", {"family": "F", "question": "What?"}))
        for bad in ({}, {"undecided": ""}, {"not_applicable": ""}, {"undecided": "What?", "not_applicable": "Why."}, {"families": "x"}, "text", None):
            self.assertIsNone(ab.family_default({"id": "F", "default": bad}), bad)
        self.assertIsNone(ab.family_default({"id": "F"}))

    def test_each_fault_of_an_archetype_gives_its_finding(self):
        def fault(change, needle, count=1):
            a = patterned()
            change(a)
            found = find(a, needle)
            self.assertEqual(len(found), count, (needle, ab.validate(a)))

        arch = lambda a: a["archetypes"][0]                                                   # noqa: E731
        fault(lambda a: a.pop("archetypes"), "V01 source: section 'archetypes' is missing")
        fault(lambda a: a["families"][2].update(default={"undecided": ""}), "V14 family F3: a default says in words")
        fault(lambda a: a["families"][2].update(default={"undecided": "What?", "not_applicable": "Why."}), "V14 family F3: a default says in words")
        fault(lambda a: a["families"][2].update(default={"applied": "yes"}), "V14 family F3: a default says in words")
        fault(lambda a: a["families"][2].pop("default"), "V07 node 11-10: family F3 is neither applied, nor not applicable, nor undecided")
        fault(lambda a: a["families"][2].pop("default"), "V07 node 11-20: family F3 is neither applied")
        fault(lambda a: arch(a).update(id="ARC-one"), "V14 archetype 'ARC-one': not an identifier of the form ARC-NAME")
        fault(lambda a: arch(a).update(id="PAT-ONE"), "not an identifier of the form ARC-NAME")
        fault(lambda a: a["archetypes"].append(dict(arch(a))), "V02 archetype ARC-ONE: identifier used twice")
        fault(lambda a: arch(a).update(name=""), "V14 archetype ARC-ONE: name or description missing")
        fault(lambda a: arch(a).pop("what"), "V14 archetype ARC-ONE: name or description missing")
        fault(lambda a: arch(a).update(drawn_from="11-90"), "V14 archetype ARC-ONE: drawn from 11-90, which has no plate")
        fault(lambda a: arch(a)["not_applicable"].append({"family": "F9", "why": "x"}), "V03 archetype ARC-ONE: unknown family 'F9'")
        fault(lambda a: arch(a)["not_applicable"].append({"family": "F1", "why": "x"}), "V07 archetype ARC-ONE: family F1 appears more than once")
        fault(lambda a: arch(a)["not_applicable"][0].update(why=""), "V07 archetype ARC-ONE: F2 is not applicable without a reason")
        fault(lambda a: arch(a).update(undecided=[{"family": "F3", "question": ""}]), "V07 archetype ARC-ONE: F3 is undecided without a question")
        fault(lambda a: arch(a)["families"][0].update(where="Z"), "V04 archetype ARC-ONE: F1 has no known item location")
        fault(lambda a: arch(a)["families"][0].update(info_codes=[]), "V04 archetype ARC-ONE: F1 is applied with no information code")
        fault(lambda a: arch(a)["families"][0].update(info_codes=["040", "520"]), "V04 archetype ARC-ONE: information code 520 is not a code of F1")
        fault(lambda a: arch(a).update(undecided=[{"family": "F3", "question": "A question for every node?"}]), "V14 archetype ARC-ONE: F3 says what the family says for every node")
        fault(lambda a: a["archetypes"].append({"id": "ARC-TWO", "name": "Second kind", "what": "Another.", "not_applicable": [{"family": "F2", "why": "No."}]}),
              "V14 archetype ARC-TWO: no plate follows it")
        fault(lambda a: a["archetypes"].append({"id": "ARC-TWO", "name": "Second kind", "what": "Another."}), "V14 archetype ARC-TWO: places no family")
        fault(lambda a: a["nodes"][0].update(archetype="ARC-TWO"), "V14 node 11-10: follows 'ARC-TWO', which is not an archetype")
        fault(lambda a: a["nodes"][0].update(not_applicable=[{"family": "F2", "why": "Not for this kind."}]),
              "V14 node 11-10: F2 is stated on the plate and says what the plate gets anyway from its archetype")
        fault(lambda a: a["nodes"][1].update(undecided=[{"family": "F3", "question": "A question for every node?"}]),
              "V14 node 11-20: F3 is stated on the plate and says what the plate gets anyway from its family")
        fault(lambda a: a["nodes"][1].update(not_applicable=[{"family": "F2", "why": "x"}]), "V07 node 11-20: family F2 appears more than once")
        fault(lambda a: a["nodes"][1].update(not_applicable=[{"family": "F9", "why": "x"}]), "V03 node 11-20: unknown family 'F9'")
        fault(lambda a: a["nodes"][1]["families"][0].update(info_codes=["040"]), "V04 node 11-20: information code 040 is not a code of F2")

    def test_a_fault_of_an_archetype_is_reported_once_and_not_on_every_plate(self):
        a = patterned()
        a["archetypes"][0]["families"][0]["info_codes"] = ["040", "520"]
        self.assertEqual([f for f in ab.validate(a) if "520" in f], ["V04 archetype ARC-ONE: information code 520 is not a code of F1"])

    def test_a_plate_without_statements_of_its_own(self):
        a = patterned()
        a["nodes"][1]["families"] = []                                    # an empty list and a missing list are the same
        self.assertEqual(find(a, "V04"), [])
        self.assertEqual([r["origin"] for r in ab.resolve(a)["nodes"][1]["not_applicable"]], ["archetype"])
        del a["nodes"][1]["families"]
        self.assertEqual(ab.resolve(a)["nodes"][1]["families"][0]["origin"], "archetype")

    def test_plate_names_its_archetype_and_who_places_each_family(self):
        text = ab.render_plate(patterned(), "11-10", "f" * 64)
        top = text[text.index("## In short"):text.index("## 1. The node")]
        self.assertIn("- **Archetype**: [First kind](../catalogue.md#arc-one) (ARC-ONE). The plate itself places 1 of 3 families: F1.\n", top)
        self.assertIn("- **Open**: 1 open point, 0 questions of its own; 1 more question is asked once for all plates, in the [catalogue](../catalogue.md).\n", top)
        self.assertIn("| F1 | First family | 040 | on the product | the node | Chap 1 | plate |", text)
        self.assertNotIn("as this plate says", text)
        self.assertIn("Not applicable by a rule written once, with the reason in the [catalogue](../catalogue.md): by the archetype F2.\n", text)
        self.assertIn("Undecided, and asked once for all plates in the [catalogue](../catalogue.md): by the family itself F3.\n", text)
        self.assertNotIn("Not for this kind.", text)                      # the reason stands once, in the catalogue
        other = ab.render_plate(patterned(), "11-20", "f" * 64)
        self.assertIn("The plate itself places 1 of 3 families: F2.\n", other)
        self.assertIn("| F1 | First family | 040, 041† | on the product | the node | Chap 1 | archetype |\n| F2 | Second family | 520† | on the bench | generic system 05 | Chap 2 | plate |", other)
        self.assertNotIn("Not applicable", other)
        a = patterned()
        a["nodes"][0]["undecided"] = [{"family": "F3", "question": "A question of this node?"}]
        a["archetypes"][0]["undecided"] = [{"family": "F3", "question": "Never read."}]
        own = ab.render_plate(a, "11-10", "f" * 64)
        self.assertIn("- **Open**: 1 open point, 1 question of its own.\n", own)
        self.assertIn("Undecided, asked by this plate:\n\n- F3 (Third family): A question of this node?\n", own)
        self.assertIn("The plate itself places 2 of 3 families: F1, F3.\n", own)
        self.assertIn("Undecided, and asked once for all plates in the [catalogue](../catalogue.md): by the archetype F3.\n", ab.render_plate(a, "11-20", "f" * 64))
        a = patterned()
        a["nodes"][0]["not_applicable"] = [{"family": "F3", "why": "No."}]
        del a["nodes"][1]["families"]
        a["archetypes"][0]["not_applicable"] = []
        a["families"][1]["default"] = {"not_applicable": "Elsewhere."}
        self.assertEqual(ab.validate(a), [])
        both = ab.render_plate(a, "11-10", "f" * 64)
        self.assertIn("Not applicable, as this plate says:\n\n- F3 (Third family): No.\n\nNot applicable by a rule written once, with the reason in the [catalogue](../catalogue.md): by the family itself F2.\n", both)
        self.assertIn("The plate itself places 0 of 3 families.\n", ab.render_plate(a, "11-20", "f" * 64))

    def test_page_of_a_system_counts_the_questions_of_the_plate_alone(self):
        a = patterned()
        a["nodes"][0]["undecided"] = [{"family": "F3", "question": "A question of this node?"}]
        text = ab.render_system(a, "11", "f" * 64)
        self.assertIn("| 1 open point, 1 question of its own |\n", text)
        self.assertIn("| 0 open points, 0 questions of its own |\n", text)

    def test_catalogue_lists_the_archetypes_and_the_defaults(self):
        text = ab.render_catalogue(patterned(), "f" * 64)
        self.assertIn("What a family says for every node that states nothing else (rule R9):\n\n| Family | Says | Reason or question |\n| --- | --- | --- |\n"
                      "| F3 | undecided | A question for every node? |\n", text)
        self.assertIn("(rule R9).\n\n### ARC-ONE\n\n**First kind.** A kind of section. Drawn from the plate [11-20](11/11-20.md).\n\nFollowed by: [11-10](11/11-10.md), [11-20](11/11-20.md).\n\n"
                      "| Family | Says | Information codes, reason or question |\n| --- | --- | --- |\n| F1 | publishes | 040, 041 (on the product) |\n"
                      "| F2 | not applicable | Not for this kind. |\n\nLeft to the plate or to the family's own rule: F3.\n\n## 6. Artifact types", text)
        self.assertNotIn("None in this issue.", text)
        a = patterned()
        a["archetypes"][0].pop("drawn_from")
        a["archetypes"][0]["undecided"] = [{"family": "F3", "question": "A question of this kind?"}]
        a["families"][1]["default"] = {"not_applicable": "Elsewhere."}
        text = ab.render_catalogue(a, "f" * 64)
        self.assertIn("**First kind.** A kind of section.\n\nFollowed by", text)
        self.assertIn("| F3 | undecided | A question of this kind? |\n\n## 6. Artifact types", text)       # every family placed: no line on what is left
        self.assertIn("| F2 | not applicable | Elsewhere. |\n| F3 | undecided | A question for every node? |\n", text)

    def test_a_page_names_its_content_and_changes_only_with_it(self):
        a = patterned()
        for name in ("11/11-10.md", "11/11-20.md", "11/README.md", "12/README.md"):
            text = ab.outputs(a, "f" * 64)[name]
            body, tail = text[:text.index("## Document control")], text[text.index("## Document control"):]
            self.assertIn(f"| Version | content {ab.sha(body)[:16]}: the first 16 characters of the SHA-256 of the text above this heading. "
                          "The issue of the atlas and its date stand in the list of systems. |\n| Status | Proposed. Not ratified, not audited. |\n"
                          "| Generated | by atlas_build.py from atlas.json. Do not edit by hand: change the source and build again. |\n", tail)
            for absent in ("0.0.1", "2000-01-01", ab.TOOL_VERSION, "ffffffff"):
                self.assertNotIn(absent, text, (name, absent))
        b = patterned()
        b["atlas"].update(version="9.9.9", date="2099-01-01")
        b["nodes"][1]["open"] = ["A new open point."]
        before, after = ab.outputs(a, "f" * 64), ab.outputs(b, "e" * 64, CODES, "c" * 64)
        plain = ab.outputs(b, "e" * 64)
        self.assertEqual(sorted(n for n in before if before[n] != plain[n]), ["11/11-20.md", "11/README.md", "README.md", "catalogue.md"])
        self.assertEqual(before["12/README.md"], after["12/README.md"])       # a page without artifact codes is the same with a register
        self.assertIn("| Version | 9.9.9 |\n| Date | 2099-01-01 |", plain["README.md"])
        self.assertIn(f"by atlas_build.py {ab.TOOL_VERSION} from atlas.json (SHA-256 eeeeeeeeeeeeeeee…).", plain["catalogue.md"])

    def test_query_and_stats_know_the_archetypes(self):
        self.assertEqual(ab.query(patterned(), "archetype", "ARC-ONE"),
                         ["ARC-ONE First kind: followed by 11-10, 11-20", "  F1          publishes: 040, 041", "  F2          not applicable",
                          "  plate 11-10 places itself: F1", "  plate 11-20 places itself: F2"])
        a = patterned()
        del a["nodes"][1]["families"]
        a["archetypes"][0]["not_applicable"] = []
        a["families"][1]["default"] = {"not_applicable": "Elsewhere."}
        self.assertEqual(ab.query(a, "archetype", "ARC-ONE")[-1], "  plate 11-20 places itself: nothing")
        with self.assertRaises(KeyError):
            ab.query(patterned(), "archetype", "ARC-TWO")
        self.assertEqual(ab.query(patterned(), "family", "F3")[-2:], ["  plate 11-10: undecided", "  plate 11-20: undecided"])
        self.assertEqual(ab.Model(ab.resolve(patterned())).followers("ARC-ONE"), ["11-10", "11-20"])
        self.assertEqual(ab.Model(ab.resolve(tiny())).followers("ARC-ONE"), [])


class CommandLineWithArchetypes(CommandLine):
    """The same calls on the invented atlas that has an archetype: nothing of the command line depends on how a plate is written."""

    def setUp(self):
        super().setUp()
        self.write(patterned())

    def test_check(self):
        code, out, _ = self.run_tool("check", self.src)
        self.assertEqual((code, out.splitlines()[0]), (0, "check: no finding (6 artifact types, 3 families, 1 archetype, 2 plates)"))

    def test_stats_and_queries(self):
        code, out, _ = self.run_tool("stats", self.src)
        self.assertEqual((code, out.splitlines()[-1]), (0, "families placed on the plates: 6; by the plates themselves 2, by archetypes 2, by the families 2"))
        code, out, _ = self.run_tool("query", self.src, "archetype", "ARC-ONE")
        self.assertEqual((code, out.splitlines()[0]), (0, "ARC-ONE First kind: followed by 11-10, 11-20"))
        self.assertEqual(self.run_tool("query", self.src, "archetype", "ARC-TWO")[0], 2)
        self.assertEqual(self.run_tool("query", self.src, "archetype")[0], 2)

    def test_plan_writes_nothing_and_apply_then_verify(self):
        out = os.path.join(self.dir, "gen")
        self.assertEqual(self.run_tool("apply", self.src, "--out", out)[0], 0)
        self.assertEqual(self.run_tool("verify", self.src, "--out", out)[0], 0)
        self.assertEqual(self.run_tool("apply", self.src, "--out", out, "--replace")[0], 0)      # its own pages are recognised by the line of the tool
        for name in ("11/11-10.md", "11/README.md", "README.md", "catalogue.md", "links.csv"):
            self.assertTrue(ab.written_by_this_tool(os.path.join(out, *name.split("/")), name), name)
        a = patterned()
        a["nodes"][0]["archetype"] = "ARC-TWO"
        self.write(a)
        code, text, _ = self.run_tool("apply", self.src, "--out", os.path.join(self.dir, "other"))
        self.assertEqual((code, os.path.exists(os.path.join(self.dir, "other"))), (1, False))       # a source with a finding generates nothing
        self.assertIn("V14 node 11-10: follows 'ARC-TWO', which is not an archetype", text)


if __name__ == "__main__":
    unittest.main()
