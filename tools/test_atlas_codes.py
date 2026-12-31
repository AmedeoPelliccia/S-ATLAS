"""Tests of atlas_codes.py on an invented atlas. Nothing here comes from S1000D or from the real atlas.

  python -m unittest test_atlas_codes.py -v
"""
import contextlib
import copy
import importlib.util
import io
import json
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("atlas_codes", os.path.join(HERE, "atlas_codes.py"))
ac = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ac)

DAY = "2030-01-02"


def typ(ident, kind, needs=(), opt=(), safety=False):
    return {"id": ident, "kind": kind, "name": "Name of " + ident, "action": "Make " + ident, "needs": list(needs),
            "needs_if_present": list(opt), "evolution": "EV-X", "safety": safety, "note": ""}


def source():
    """Six types in five classes, two families, two nodes. Listed out of class order on purpose."""
    return {
        "atlas": {"version": "9.1.0"},
        "kinds": {"requirement": "what it must do", "definition": "what it is", "analysis": "shown by reasoning",
                  "test": "shown by test", "approval": "agreed"},
        "artifact_types": [typ("R-A", "requirement"), typ("P-A", "approval", ["T-A"]), typ("D-A", "definition", ["R-A"]),
                           typ("A-A", "analysis", ["D-A"], ["D-B"], safety=True), typ("D-B", "definition", ["D-A"]),
                           typ("T-A", "test", ["A-A"])],
        "families": [
            {"id": "F-ONE", "name": "First family", "info_codes": ["040", "041"], "home": "node",
             "needs": [{"artifact": "D-A", "basis": "PRACTICE", "ref": "", "note": "n1"}],
             "gates": [{"artifact": "P-A", "state": "approved", "basis": "PROFILE", "ref": "r1", "note": ""}]},
            {"id": "F-TWO", "name": "Second family", "info_codes": ["520", "041"], "home": "05",
             "needs": [{"artifact": "D-B", "basis": "S1000D", "ref": "x", "note": ""},
                       {"artifact": "A-A", "basis": "PRACTICE", "ref": "", "note": ""}],
             "gates": []}],
        "nodes": [
            {"code": "22-20", "label": "Second", "families": [{"family": "F-ONE", "where": "A", "info_codes": ["040"]}],
             "adds": [{"artifact": "T-A", "for": [], "basis": "PRACTICE", "ref": "", "why": "evidence only"}]},
            {"code": "11-10", "label": "First",
             "families": [{"family": "F-ONE", "where": "A", "info_codes": ["041", "040"]},
                          {"family": "F-TWO", "where": "C", "info_codes": ["520"]}],
             "adds": [{"artifact": "A-A", "for": ["F-ONE"], "basis": "PROFILE", "ref": "p", "why": "because"}]}]}


def first(data=None, date=DAY):
    return ac.build(ac.Atlas(data or source()), [], date)


def slurp(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def codes(rows, status=None):
    return {r["type_id"]: r["code"] for r in rows if status is None or r["status"] == status}


class Assignment(unittest.TestCase):
    def test_first_issue_numbers_each_class_in_the_order_of_the_atlas(self):
        rows, report = first()
        self.assertEqual(codes(rows), {"R-A": "RQ001", "D-A": "DF001", "D-B": "DF002", "A-A": "AN001",
                                       "T-A": "TS001", "P-A": "AP001"})
        self.assertEqual([c for c, _ in report["new"]], ["RQ001", "AP001", "DF001", "AN001", "DF002", "TS001"])
        self.assertEqual(report["kept"], [])

    def test_register_is_sorted_by_class_then_number(self):
        rows, _ = first()
        self.assertEqual([r["code"] for r in rows], ["RQ001", "DF001", "DF002", "AN001", "TS001", "AP001"])

    def test_new_rows_are_proposed_and_dated(self):
        rows, _ = first()
        for r in rows:
            self.assertEqual((r["status"], r["assigned_on"], r["atlas_issue"], r["superseded_by"]), ("proposed", DAY, "9.1.0", ""))
            self.assertEqual(r["class"], r["code"][:2])

    def test_traced_at_names_the_plates_that_show_the_type(self):
        rows, _ = first()
        at = {r["type_id"]: r["traced_at"] for r in rows}
        self.assertEqual(at["D-B"], "11-10")                  # an optional need does not bring D-B onto plate 22-20
        self.assertEqual(at["R-A"], "22-20 11-10")            # brought in by what D-A needs
        self.assertEqual(at["T-A"], "22-20 11-10")            # evidence on one plate, needed by the gate on the other

    def test_second_run_changes_nothing(self):
        rows, _ = first()
        again, report = ac.build(ac.Atlas(source()), rows, "2031-05-06")
        self.assertEqual(again, rows)
        self.assertEqual((len(report["kept"]), report["new"]), (6, []))
        self.assertFalse(ac.to_look_at(report))

    def test_a_type_listed_in_the_middle_takes_the_next_number_and_moves_no_code(self):
        rows, _ = first()
        data = source()
        data["artifact_types"].insert(1, typ("D-0", "definition", ["R-A"]))
        data["artifact_types"].append(typ("A-Z", "analysis", ["D-0"]))
        again, report = ac.build(ac.Atlas(data), rows, "2031-05-06")
        self.assertEqual(report["new"], [("DF003", "D-0"), ("AN002", "A-Z")])
        self.assertEqual({k: v for k, v in codes(again).items() if k in codes(rows)}, codes(rows))
        new = {r["code"]: r for r in again}
        self.assertEqual((new["DF003"]["assigned_on"], new["DF001"]["assigned_on"]), ("2031-05-06", DAY))

    def test_a_removed_type_is_withdrawn_and_its_number_is_not_used_again(self):
        rows, _ = first()
        data = source()
        data["artifact_types"] = [t for t in data["artifact_types"] if t["id"] != "P-A"]
        data["families"][0]["gates"] = []
        data["artifact_types"].append(typ("P-B", "approval", ["T-A"]))
        again, report = ac.build(ac.Atlas(data), rows, "2031-05-06")
        by = {r["code"]: r for r in again}
        self.assertEqual((by["AP001"]["status"], by["AP001"]["type_id"], by["AP001"]["title"]), ("withdrawn", "P-A", "Name of P-A"))
        self.assertEqual(report["retired"], [("AP001", "P-A")])
        self.assertEqual(report["new"], [("AP002", "P-B")])
        self.assertTrue(ac.to_look_at(report))
        third, report = ac.build(ac.Atlas(data), again, "2032-01-01")
        self.assertEqual((third, report["retired"], report["new"]), (again, [], []))

    def test_the_previous_register_is_left_as_it_was(self):
        rows, _ = first()
        before = copy.deepcopy(rows)
        data = source()
        data["artifact_types"] = [t for t in data["artifact_types"] if t["id"] != "P-A"]
        data["families"][0]["gates"] = []
        data["artifact_types"][2]["kind"] = "test"            # A-A
        data["artifact_types"].append(typ("D-Z", "definition", ["D-A"]))
        ac.build(ac.Atlas(data), rows, "2031-05-06")
        self.assertEqual(rows, before)

    def test_a_change_of_kind_supersedes_the_code(self):
        rows, _ = first()
        data = source()
        data["artifact_types"][3]["kind"] = "test"            # A-A, was an analysis
        again, report = ac.build(ac.Atlas(data), rows, "2031-05-06")
        by = {r["code"]: r for r in again}
        self.assertEqual((by["AN001"]["status"], by["AN001"]["superseded_by"]), ("superseded", "TS002"))
        self.assertEqual((by["TS002"]["type_id"], by["TS002"]["status"]), ("A-A", "proposed"))
        self.assertEqual(report["reclassified"], [("AN001", "TS002", "A-A")])
        self.assertEqual(by["TS001"]["needs"], "TS002")        # T-A needs A-A under its new code
        self.assertEqual(ac.check_rows(again), [])
        self.assertTrue(ac.to_look_at(report))

    def test_rename_keeps_the_code(self):
        rows, _ = first()
        data = source()
        text = json.dumps(data).replace('"D-B"', '"D-NEW"')
        again, report = ac.build(ac.Atlas(json.loads(text)), rows, "2031-05-06", [("D-B", "D-NEW")])
        self.assertEqual(codes(again)["D-NEW"], "DF002")
        self.assertEqual((report["renamed"], report["new"], report["retired"]), ([("DF002", "D-B", "D-NEW")], [], []))

    def test_rename_is_refused_when_it_cannot_hold(self):
        rows, _ = first()
        for pair, word in ((("NO-SUCH", "D-A"), "no code in use"), (("D-B", "NO-SUCH"), "does not list"),
                           (("D-B", "D-A"), "has a code already")):
            with self.assertRaisesRegex(ValueError, word):
                ac.build(ac.Atlas(source()), rows, DAY, [pair])

    def test_what_a_hand_wrote_is_carried(self):
        rows, _ = first()
        rows[1]["status"], rows[1]["note"] = "defined", "accepted by the owner"
        again, report = ac.build(ac.Atlas(source()), rows, "2031-05-06")
        self.assertEqual((again[1]["status"], again[1]["note"], again[1]["code"]), ("defined", "accepted by the owner", "DF001"))
        self.assertEqual(len(report["kept"]), 6)

    def test_a_type_whose_code_a_hand_retired_gets_a_new_code(self):
        rows, _ = first()
        rows[3]["status"] = "withdrawn"                       # AN001, and A-A is still in the atlas
        again, report = ac.build(ac.Atlas(source()), rows, "2031-05-06")
        self.assertEqual(report["new"], [("AN002", "A-A")])
        self.assertEqual({r["code"]: r["status"] for r in again}["AN001"], "withdrawn")

    def test_a_full_class_is_refused(self):
        old = ac.LAST
        ac.LAST = 1
        try:
            with self.assertRaisesRegex(ValueError, "class DF is full"):
                first()
        finally:
            ac.LAST = old

    def test_date_must_be_a_date(self):
        for bad in ("2030-1-2", "02/01/2030", "2030-02-30", "20300102", "2030-01-02T00:00", ""):
            with self.assertRaisesRegex(ValueError, "not a date"):
                first(date=bad)


class Archetypes(unittest.TestCase):
    def followed(self):
        """The invented atlas with its first plate written through an archetype and a default of a family."""
        data = source()
        data["archetypes"] = [{"id": "ARC-ONE", "name": "Kind", "what": "A kind.", "families": [{"family": "F-ONE", "where": "A", "info_codes": ["040"]}]}]
        data["families"][1]["default"] = {"not_applicable": "Elsewhere."}
        data["nodes"][0]["archetype"] = "ARC-ONE"
        del data["nodes"][0]["families"]
        return data

    def test_a_plate_that_follows_an_archetype_counts_like_one_written_in_full(self):
        self.assertEqual(first(self.followed()), first())
        atlas = ac.Atlas(self.followed())
        self.assertEqual([(r["family"], r["info_codes"]) for r in atlas.nodes[0]["families"]], [("F-ONE", ["040"])])
        self.assertEqual(ac.story(atlas, {t["id"]: t["id"] for t in atlas.types}), ac.story(ac.Atlas(source()), {t["id"]: t["id"] for t in atlas.types}))

    def test_the_build_tool_has_to_stand_beside(self):
        kept = ac.BUILD_TOOL
        ac.BUILD_TOOL = os.path.join(os.path.dirname(kept), "no_such_tool.py")
        try:
            with self.assertRaises(ValueError) as caught:
                ac.Atlas(source())
        finally:
            ac.BUILD_TOOL = kept
        self.assertIn("atlas_build.py has to stand beside this tool", str(caught.exception))
        self.assertEqual(first(), first())                                # and with the tool beside it the atlas is read again


class Description(unittest.TestCase):
    def test_needs_are_written_as_codes(self):
        by = {r["type_id"]: r for r in first()[0]}
        self.assertEqual((by["A-A"]["needs"], by["A-A"]["needs_if_present"]), ("DF001", "DF002"))
        self.assertEqual((by["R-A"]["needs"], by["T-A"]["needs"], by["P-A"]["needs"]), ("", "AN001", "TS001"))

    def test_what_a_type_feeds(self):
        by = {r["type_id"]: r for r in first()[0]}
        self.assertEqual((by["D-A"]["source_for"], by["D-A"]["gate_for"], by["D-A"]["n_info_codes"]), ("F-ONE", "", "2"))
        self.assertEqual((by["A-A"]["source_for"], by["A-A"]["n_info_codes"]), ("F-TWO", "2"))
        self.assertEqual((by["P-A"]["source_for"], by["P-A"]["gate_for"], by["P-A"]["n_info_codes"]), ("", "F-ONE", "0"))

    def test_information_codes_are_counted_once(self):
        data = source()
        data["families"][1]["needs"].append({"artifact": "D-A", "basis": "PRACTICE", "ref": "", "note": ""})
        by = {r["type_id"]: r for r in first(data)[0]}
        self.assertEqual((by["D-A"]["source_for"], by["D-A"]["n_info_codes"]), ("F-ONE F-TWO", "3"))   # 040, 041, 520

    def test_title_action_safety_evolution_and_plates(self):
        by = {r["type_id"]: r for r in first()[0]}
        a = by["A-A"]
        self.assertEqual((a["title"], a["kind"], a["action"], a["safety"], a["evolution"]),
                         ("Name of A-A", "analysis", "Make A-A", "yes", "EV-X"))
        self.assertEqual((by["D-A"]["safety"], by["D-B"]["plates"], by["D-A"]["plates"]), ("no", "11-10", "22-20 11-10"))

    def test_codes_in_a_cell_follow_the_order_of_the_register(self):
        data = source()
        data["artifact_types"].append(typ("Z-A", "approval", ["T-A", "A-A", "D-A", "R-A"]))
        by = {r["type_id"]: r for r in first(data)[0]}
        self.assertEqual(by["Z-A"]["needs"], "RQ001 DF001 AN001 TS001")


class LookAlikes(unittest.TestCase):
    def test_two_types_with_the_same_role_are_reported(self):
        data = source()
        data["artifact_types"] += [typ("A-X", "analysis", ["D-A"]), typ("A-Y", "analysis", ["D-A"])]
        _, report = first(data)
        self.assertEqual(report["alike"], [["AN002", "AN003"]])
        self.assertTrue(ac.to_look_at(report))

    def test_a_different_need_kind_or_use_tells_them_apart(self):
        for change in ("need", "optional", "kind", "used", "used if present", "source", "gate", "added", "added for a family"):
            data = source()
            x, y = typ("A-X", "analysis", ["D-A"]), typ("A-Y", "analysis", ["D-A"])
            data["artifact_types"] += [x, y]
            if change == "need":
                y["needs"] = ["D-B"]
            elif change == "optional":
                y["needs_if_present"] = ["D-B"]
            elif change == "kind":
                y["kind"] = "test"
            elif change == "used":
                data["artifact_types"].append(typ("T-Z", "test", ["A-Y"]))
            elif change == "used if present":
                data["artifact_types"].append(typ("T-Z", "test", [], ["A-Y"]))
            elif change == "added for a family":
                data["nodes"][0]["adds"].append({"artifact": "A-Y", "for": ["F-ONE"], "basis": "PRACTICE", "ref": "", "why": "w"})
            elif change == "source":
                data["families"][0]["needs"].append({"artifact": "A-Y", "basis": "PRACTICE", "ref": "", "note": ""})
            elif change == "gate":
                data["families"][0]["gates"].append({"artifact": "A-Y", "state": "s", "basis": "PRACTICE", "ref": "", "note": ""})
            else:
                data["nodes"][0]["adds"].append({"artifact": "A-Y", "for": [], "basis": "PRACTICE", "ref": "", "why": "w"})
            self.assertEqual(first(data)[1]["alike"], [], change)

    def test_the_invented_atlas_has_no_look_alikes(self):
        self.assertEqual(first()[1]["alike"], [])


class Plates(unittest.TestCase):
    def test_links_of_a_plate(self):
        atlas = ac.Atlas(source())
        got = [(l["family"], l["artifact"], l["role"], l["state"], l["origin"], l["basis"], l["ref"], l["note"], l["where"], l["info_codes"])
               for l in atlas.links(atlas.nodes[1])]
        self.assertEqual(got, [
            ("F-ONE", "D-A", "need", "", "rule", "PRACTICE", "", "n1", "A", ["041", "040"]),
            ("F-ONE", "P-A", "gate", "approved", "rule", "PROFILE", "r1", "", "A", ["041", "040"]),
            ("F-TWO", "D-B", "need", "", "rule", "S1000D", "x", "", "C", ["520"]),
            ("F-TWO", "A-A", "need", "", "rule", "PRACTICE", "", "", "C", ["520"]),
            ("F-ONE", "A-A", "need", "", "plate", "PROFILE", "p", "because", "A", ["041", "040"])])

    def test_evidence_is_a_link_without_family(self):
        atlas = ac.Atlas(source())
        last = atlas.links(atlas.nodes[0])[-1]
        self.assertEqual((last["family"], last["artifact"], last["role"], last["origin"], last["info_codes"], last["note"]),
                         ("", "T-A", "evidence", "plate", [], "evidence only"))

    def test_present_is_the_closure_of_required_needs(self):
        atlas = ac.Atlas(source())
        self.assertEqual(atlas.present(atlas.nodes[0]), {"D-A", "R-A", "P-A", "T-A", "A-A"})
        self.assertEqual(atlas.present(atlas.nodes[1]), {"D-A", "R-A", "P-A", "T-A", "A-A", "D-B"})

    def test_evidence_brings_its_type_and_what_it_needs_onto_the_plate(self):
        data = source()
        data["artifact_types"] += [typ("D-C", "definition"), typ("T-B", "test", ["D-C"], ["D-B"])]
        data["nodes"][0]["adds"].append({"artifact": "T-B", "for": [], "basis": "PRACTICE", "ref": "", "why": "w"})
        atlas = ac.Atlas(data)
        self.assertEqual(atlas.present(atlas.nodes[0]), {"D-A", "R-A", "P-A", "T-A", "A-A", "T-B", "D-C"})
        by = {r["type_id"]: r for r in ac.build(atlas, [], DAY)[0]}
        self.assertEqual((by["T-B"]["traced_at"], by["T-B"]["plates"], by["D-C"]["plates"]), ("22-20", "22-20", "22-20"))

    def test_story_lists_codes_in_the_order_of_the_register(self):
        data = source()
        data["families"][1]["needs"].reverse()                # the analysis is now named before the definition
        data["families"][1]["gates"] = [{"artifact": "T-A", "state": "s", "basis": "PRACTICE", "ref": "", "note": ""},
                                        {"artifact": "D-A", "state": "s", "basis": "PRACTICE", "ref": "", "note": ""}]
        report = first(data)[1]
        row = [s for s in ac.story(ac.Atlas(data), report["code_of"]) if s["info_code"] == "520"][0]
        self.assertEqual((row["sources"], row["gates"]), ("DF002 AN001", "DF001 TS001"))

    def test_story_by_node_and_information_code(self):
        rows, report = first()
        got = [(s["node"], s["info_code"], s["where"], s["family"], s["home"], s["sources"], s["gates"])
               for s in ac.story(ac.Atlas(source()), report["code_of"])]
        self.assertEqual(got, [("11-10", "040", "A", "F-ONE", "node", "DF001 AN001", "AP001"),
                               ("11-10", "041", "A", "F-ONE", "node", "DF001 AN001", "AP001"),
                               ("11-10", "520", "C", "F-TWO", "05", "DF002 AN001", ""),
                               ("22-20", "040", "A", "F-ONE", "node", "DF001", "AP001")])


class InformationCodes(unittest.TestCase):
    STATUS = {"040": "defined", "041": "defined, not for new projects"}

    def test_codes_that_the_register_does_not_give_as_defined(self):
        self.assertEqual(ac.closed_codes(ac.Atlas(source()), self.STATUS),
                         [("041", "defined, not for new projects", "F-ONE", "11-10"),
                          ("520", "not in the register", "F-TWO", "11-10"),
                          ("041", "defined, not for new projects", "F-TWO", "")])

    def test_nothing_to_report_when_every_code_is_defined(self):
        self.assertEqual(ac.closed_codes(ac.Atlas(source()), {"040": "defined", "041": "defined", "520": "defined"}), [])

    def test_a_code_that_only_a_plate_names_is_reported_too(self):
        data = source()
        data["nodes"][0]["families"][0]["info_codes"].append("999")
        got = ac.closed_codes(ac.Atlas(data), {"040": "defined", "041": "defined", "520": "defined", "999": "not available"})
        self.assertEqual(got, [("999", "not available", "F-ONE", "22-20")])

    def test_story_carries_the_status_only_when_a_register_is_given(self):
        atlas, code_of = ac.Atlas(source()), first()[1]["code_of"]
        self.assertEqual([s["ic_status"] for s in ac.story(atlas, code_of, self.STATUS)],
                         ["defined", "defined, not for new projects", "not in the register", "defined"])
        self.assertEqual({s["ic_status"] for s in ac.story(atlas, code_of)}, {""})

    def test_report_and_status(self):
        rows, report = first()
        atlas = ac.Atlas(source())
        self.assertFalse(ac.to_look_at(report))
        report["closed"] = []
        self.assertFalse(ac.to_look_at(report))
        report["closed"] = ac.closed_codes(atlas, self.STATUS)
        self.assertTrue(ac.to_look_at(report))
        text = "\n".join(ac.tell(report, rows, atlas))
        self.assertIn("LOOK information code 041  family F-ONE, plates 11-10: defined, not for new projects", text)
        self.assertIn("LOOK information code 041  family F-TWO, plates none: defined, not for new projects", text)


class Source(unittest.TestCase):
    def refused(self, change, word):
        data = source()
        change(data)
        with self.assertRaisesRegex(ValueError, word):
            ac.Atlas(data)

    def test_a_kind_without_class_is_refused(self):
        self.refused(lambda d: d["artifact_types"][0].update(kind="record"), "has no class of codes")

    def test_a_type_listed_twice_is_refused(self):
        self.refused(lambda d: d["artifact_types"].append(typ("D-A", "definition")), "twice")

    def test_unknown_names_are_refused(self):
        self.refused(lambda d: d["artifact_types"][2]["needs"].append("NO"), "D-A names artifact type NO")
        self.refused(lambda d: d["artifact_types"][2]["needs_if_present"].append("NO"), "names artifact type NO")
        self.refused(lambda d: d["families"][0]["needs"][0].update(artifact="NO"), "F-ONE names artifact type NO")
        self.refused(lambda d: d["families"][0]["gates"][0].update(artifact="NO"), "F-ONE names artifact type NO")
        self.refused(lambda d: d["nodes"][0]["adds"][0].update(artifact="NO"), "node 22-20 names artifact type NO")
        self.refused(lambda d: d["nodes"][0]["families"][0].update(family="F-NO"), "node 22-20 names family F-NO")
        self.refused(lambda d: d["nodes"][1]["adds"][0].update({"for": ["F-NO"]}), "node 11-10 names family F-NO")

    def test_a_missing_entry_is_refused(self):
        self.refused(lambda d: d.pop("families"), "lacks an expected entry")
        self.refused(lambda d: d["artifact_types"][0].pop("needs"), "lacks an expected entry")
        self.refused(lambda d: d["atlas"].pop("version"), "lacks an expected entry")


class Register(unittest.TestCase):
    def rows(self):
        return first()[0]

    def problem(self, change, word):
        rows = self.rows()
        change(rows)
        found = ac.check_rows(rows)
        self.assertTrue(any(word in p for p in found), found)
        with self.assertRaisesRegex(ValueError, "not accepted"):
            ac.build(ac.Atlas(source()), rows, DAY)

    def test_a_generated_register_is_accepted(self):
        self.assertEqual(ac.check_rows(self.rows()), [])
        self.assertEqual(ac.check_rows([]), [])

    def test_form_of_the_code(self):
        for good in ("RQ001", "AP999", "DF010"):
            self.assertTrue(ac.CODE.match(good), good)
        for bad in ("RQ1", "RQ0001", "rq001", "R0001", "RQ-01", "IQ001", "RO001", "RQ00A", " RQ001", "RQ001 "):
            self.assertFalse(ac.CODE.match(bad), bad)
        self.problem(lambda r: r[0].update(code="RQ000"), "is not a code")
        self.problem(lambda r: r[0].update(code="XX001", **{"class": "XX"}), "is not a code")
        self.problem(lambda r: r[0].update(code="RQ1"), "is not a code")

    def test_a_code_stands_once(self):
        self.problem(lambda r: r.append(dict(r[1], type_id="OTHER")), "stands twice")

    def test_class_column_agrees_with_the_code(self):
        self.problem(lambda r: r[1].update({"class": "AN"}), "stands under class")

    def test_status_is_one_of_four(self):
        self.problem(lambda r: r[1].update(status="approved"), "has the status")
        self.problem(lambda r: r[1].update(status=""), "has the status")

    def test_a_row_names_its_type_and_its_date(self):
        self.problem(lambda r: r[1].update(type_id=""), "names no artifact type")
        self.problem(lambda r: r[1].update(assigned_on="yesterday"), "no date of assignment")
        self.problem(lambda r: r[1].update(assigned_on="2030-13-01"), "no date of assignment")

    def test_rows_are_never_deleted(self):
        self.problem(lambda r: r.pop(1), "code DF001 is missing")

    def test_one_code_in_use_for_a_type(self):
        self.problem(lambda r: r[2].update(type_id="D-A"), "has two codes in use: DF001 and DF002")

    def test_successors(self):
        self.problem(lambda r: r[1].update(superseded_by="DF002"), "names a successor")
        self.problem(lambda r: r[1].update(status="superseded", superseded_by=""), "chain of successors")
        self.problem(lambda r: r[1].update(status="superseded", superseded_by="DF009"), "chain of successors")
        self.problem(lambda r: r[1].update(status="superseded", superseded_by="DF001"), "chain of successors")
        self.problem(lambda r: (r[1].update(status="superseded", superseded_by="DF002"),
                                r[2].update(status="superseded", superseded_by="DF001")), "chain of successors")
        self.problem(lambda r: r[1].update(status="withdrawn", superseded_by="DF002"), "withdrawn and names a successor")

    def test_a_chain_of_successors_is_accepted(self):
        rows = self.rows()
        rows[1].update(status="superseded", superseded_by="DF002", type_id="OLD-1")
        self.assertEqual(ac.check_rows(rows), [])
        rows[2].update(status="superseded", superseded_by="AN001", type_id="OLD-2")
        self.assertEqual(ac.check_rows(rows), [])
        rows[3].update(status="withdrawn")
        self.assertEqual(ac.check_rows(rows), [])

    def test_a_retired_type_may_share_its_name_with_a_code_in_use(self):
        rows = self.rows()
        rows[1].update(status="withdrawn", type_id="D-B")
        self.assertEqual(ac.check_rows(rows), [])


class Files(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.atlas = self.path("atlas.json")
        with open(self.atlas, "w", encoding="utf-8") as fh:
            json.dump(source(), fh)

    def path(self, name):
        return os.path.join(self.dir.name, name)

    def run_tool(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                status = ac.main(list(args))
            except SystemExit as stop:
                status = stop.code
        return status, out.getvalue(), err.getvalue()

    def test_csv_text_round_trip(self):
        rows = first()[0]
        rows[0]["note"] = 'a "quoted", note'
        with open(self.path("r.csv"), "w", encoding="utf-8", newline="") as fh:
            fh.write(ac.csv_text(rows))
        self.assertEqual(ac.read_register(self.path("r.csv")), rows)
        self.assertEqual(ac.csv_text(rows).splitlines()[0], ",".join(ac.FIELDS))
        self.assertNotIn("\r", ac.csv_text(rows))

    def test_a_file_saved_by_a_spreadsheet_with_a_mark_in_front_is_read(self):
        rows = first()[0]
        with open(self.path("r.csv"), "w", encoding="utf-8-sig", newline="") as fh:
            fh.write(ac.csv_text(rows).replace("\n", "\r\n"))
        self.assertEqual(ac.read_register(self.path("r.csv")), rows)

    def test_spaces_around_a_value_are_dropped(self):
        rows = first()[0]
        text = ac.csv_text(rows).replace(",proposed,", ", proposed ,")
        with open(self.path("r.csv"), "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        self.assertEqual(ac.read_register(self.path("r.csv")), rows)

    def test_other_columns_are_refused(self):
        text = ac.csv_text(first()[0])
        for bad in (text.replace("code,class", "class,code", 1), text.replace("note\n", "note,more\n", 1), ""):
            with open(self.path("bad.csv"), "w", encoding="utf-8", newline="") as fh:
                fh.write(bad)
            with self.assertRaisesRegex(ValueError, "first line must name the columns"):
                ac.read_register(self.path("bad.csv"))
        lines = text.splitlines()
        with open(self.path("short.csv"), "w", encoding="utf-8", newline="") as fh:
            fh.write("\n".join([lines[0], lines[1], lines[2] + ",x"]) + "\n")
        with self.assertRaisesRegex(ValueError, "line 3 has 21 values, not 20"):
            ac.read_register(self.path("short.csv"))

    def test_plan_writes_nothing(self):
        status, out, _ = self.run_tool("plan", "--atlas", self.atlas)
        self.assertEqual(status, 0)
        self.assertIn("new 6", out)
        self.assertIn("new         DF002  D-B  Name of D-B", out)
        self.assertIn("highest number by class: RQ 1, DF 2, AN 1, TS 1, PR 0, SP 0, AP 1 (of 999 each)", out)
        self.assertIn("nothing written", out)
        self.assertEqual(os.listdir(self.dir.name), ["atlas.json"])

    def test_apply_writes_the_register_and_never_over_a_file(self):
        out_path = self.path("reg.csv")
        status, out, _ = self.run_tool("apply", "--atlas", self.atlas, "--date", DAY, "--out", out_path)
        self.assertEqual(status, 0)
        self.assertIn("written: " + out_path, out)
        self.assertEqual(ac.read_register(out_path), first()[0])
        before = slurp(out_path)
        status, _, err = self.run_tool("apply", "--atlas", self.atlas, "--date", DAY, "--out", out_path)
        self.assertEqual(status, 2)
        self.assertIn("never writes over a file", err)
        self.assertEqual(slurp(out_path), before)

    def test_apply_extends_a_register(self):
        one, two = self.path("one.csv"), self.path("two.csv")
        self.run_tool("apply", "--atlas", self.atlas, "--date", DAY, "--out", one)
        data = source()
        data["artifact_types"].append(typ("A-Z", "analysis", ["D-A"]))
        with open(self.path("next.json"), "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        status, out, _ = self.run_tool("apply", "--atlas", self.path("next.json"), "--register", one,
                                       "--date", "2031-05-06", "--out", two)
        self.assertEqual(status, 0)
        self.assertIn("kept 6, new 1", out)
        self.assertEqual(codes(ac.read_register(two))["A-Z"], "AN002")
        self.assertEqual(slurp(one), ac.csv_text(first()[0]))

    def test_status_one_when_there_is_something_to_look_at(self):
        one = self.path("one.csv")
        self.run_tool("apply", "--atlas", self.atlas, "--date", DAY, "--out", one)
        data = source()
        data["artifact_types"] += [typ("A-X", "analysis", ["D-A"]), typ("A-Y", "analysis", ["D-A"])]
        with open(self.path("next.json"), "w", encoding="utf-8") as fh:
            json.dump(data, fh)
        status, out, _ = self.run_tool("plan", "--atlas", self.path("next.json"), "--register", one)
        self.assertEqual(status, 1)
        self.assertIn("LOOK same role   AN002 AN003", out)
        status, _, _ = self.run_tool("apply", "--atlas", self.path("next.json"), "--register", one, "--date", DAY,
                                     "--out", self.path("two.csv"))
        self.assertEqual(status, 1)
        self.assertTrue(os.path.exists(self.path("two.csv")))

    def test_report_names_what_was_superseded_and_withdrawn(self):
        rows = first()[0]
        data = source()
        data["artifact_types"][3]["kind"] = "test"
        data["artifact_types"] = [t for t in data["artifact_types"] if t["id"] != "P-A"]
        data["families"][0]["gates"] = []
        atlas = ac.Atlas(data)
        again, report = ac.build(atlas, rows, DAY)
        text = "\n".join(ac.tell(report, again, atlas))
        self.assertIn("Register: 7 codes, 5 in use.", text)
        self.assertIn("LOOK superseded  AN001 by TS002: A-A changed kind", text)
        self.assertIn("LOOK withdrawn   AP001  the atlas no longer lists P-A", text)
        self.assertIn("superseded by a change of class 1, withdrawn 1", text)

    def test_rename_from_the_command_line(self):
        one = self.path("one.csv")
        self.run_tool("apply", "--atlas", self.atlas, "--date", DAY, "--out", one)
        with open(self.path("next.json"), "w", encoding="utf-8") as fh:
            fh.write(json.dumps(source()).replace('"D-B"', '"D-NEW"'))
        status, out, _ = self.run_tool("plan", "--atlas", self.path("next.json"), "--register", one, "--rename", "D-B=D-NEW")
        self.assertEqual(status, 0)
        self.assertIn("renamed     DF002  D-B is now D-NEW", out)
        for bad in ("D-B", "D-B=", "=D-NEW", "A=B=C"):
            status, _, err = self.run_tool("plan", "--atlas", self.path("next.json"), "--register", one, "--rename", bad)
            self.assertEqual(status, 2, bad)
            self.assertIn("--rename takes OLD_ID=NEW_ID", err)

    def codes_file(self, name, text):
        with open(self.path(name), "w", encoding="utf-8-sig", newline="") as fh:
            fh.write(text)
        return self.path(name)

    def test_register_of_information_codes_is_read(self):
        path = self.codes_file("ic.csv", "issue,code,title,status\r\n6, 040 ,Some title, defined \r\n6,912,Other,\"defined, not for new projects\"\r\n")
        self.assertEqual(ac.read_statuses(path), {"040": "defined", "912": "defined, not for new projects"})
        for bad in ("code,state\n040,defined\n", "status\ndefined\n", ""):
            with self.assertRaisesRegex(ValueError, "has the columns code and status"):
                ac.read_statuses(self.codes_file("bad.csv", bad))

    def test_information_codes_from_the_command_line(self):
        good = self.codes_file("good.csv", "code,status\n040,defined\n041,defined\n520,defined\n")
        part = self.codes_file("part.csv", "code,status\n040,defined\n041,not available\n520,defined\n")
        status, out, _ = self.run_tool("plan", "--atlas", self.atlas, "--info-codes", good)
        self.assertEqual(status, 0)
        self.assertNotIn("LOOK", out)
        status, out, _ = self.run_tool("plan", "--atlas", self.atlas, "--info-codes", part)
        self.assertEqual(status, 1)
        self.assertIn("LOOK information code 041  family F-ONE, plates 11-10: not available", out)
        status, out, _ = self.run_tool("apply", "--atlas", self.atlas, "--info-codes", part, "--date", DAY, "--out", self.path("r.csv"))
        self.assertEqual(status, 1)
        self.assertEqual(ac.read_register(self.path("r.csv")), first()[0])
        self.assertEqual(self.run_tool("plan", "--atlas", self.atlas, "--info-codes", self.path("none.csv"))[0], 2)

    def test_check_command(self):
        one = self.path("one.csv")
        self.run_tool("apply", "--atlas", self.atlas, "--date", DAY, "--out", one)
        status, out, _ = self.run_tool("check", one)
        self.assertEqual((status, out.strip()), (0, one + ": accepted"))
        text = slurp(one).replace("DF002,DF", "DF007,DF")
        with open(self.path("bad.csv"), "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        status, out, _ = self.run_tool("check", self.path("bad.csv"))
        self.assertEqual(status, 1)
        self.assertIn("class DF: code DF002 is missing", out)

    def test_wrong_calls_end_with_status_two(self):
        self.assertEqual(self.run_tool("plan")[0], 2)
        self.assertEqual(self.run_tool("apply", "--atlas", self.atlas, "--out", self.path("x.csv"))[0], 2)
        self.assertEqual(self.run_tool("apply", "--atlas", self.atlas, "--date", "2030-02-30", "--out", self.path("x.csv"))[0], 2)
        self.assertEqual(self.run_tool("plan", "--atlas", self.path("none.json"))[0], 2)
        self.assertEqual(self.run_tool("check", self.path("none.csv"))[0], 2)
        with open(self.path("not.json"), "w", encoding="utf-8") as fh:
            fh.write("{not json")
        status, _, err = self.run_tool("plan", "--atlas", self.path("not.json"))
        self.assertEqual(status, 2)
        self.assertIn("is not JSON", err)
        status, _, err = self.run_tool("apply", "--atlas", self.atlas, "--date", DAY, "--out", self.path("x.csv"),
                                       "--xlsx", self.path("x.xlsx"))
        self.assertEqual(status, 2)
        self.assertIn("--xlsx needs --issue", err)
        self.assertFalse(os.path.exists(self.path("x.csv")))

    def test_an_existing_view_stops_apply_before_anything_is_written(self):
        with open(self.path("v.xlsx"), "w") as fh:
            fh.write("mine")
        status, _, err = self.run_tool("apply", "--atlas", self.atlas, "--date", DAY, "--out", self.path("r.csv"),
                                       "--xlsx", self.path("v.xlsx"), "--issue", "0.0.1")
        self.assertEqual(status, 2)
        self.assertIn("v.xlsx exists", err)
        self.assertFalse(os.path.exists(self.path("r.csv")))
        self.assertEqual(slurp(self.path("v.xlsx")), "mine")


@unittest.skipUnless(importlib.util.find_spec("openpyxl"), "openpyxl is not installed")
class View(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        atlas = os.path.join(self.dir.name, "atlas.json")
        with open(atlas, "w", encoding="utf-8") as fh:
            json.dump(source(), fh)
        self.xlsx = os.path.join(self.dir.name, "view.xlsx")
        with contextlib.redirect_stdout(io.StringIO()):
            self.status = ac.main(["apply", "--atlas", atlas, "--date", DAY, "--out", os.path.join(self.dir.name, "r.csv"),
                                   "--xlsx", self.xlsx, "--issue", "0.0.1"])
        import openpyxl
        self.wb = openpyxl.load_workbook(self.xlsx)

    def cells(self, name):
        return [[c.value for c in row] for row in self.wb[name].iter_rows()]

    def test_sheets(self):
        self.assertEqual(self.status, 0)
        self.assertEqual(self.wb.sheetnames, ["README", "Register", "Classes", "Families", "Story", "Links"])

    def test_register_sheet_repeats_the_register(self):
        rows = first()[0]
        got = self.cells("Register")
        self.assertEqual(len(got), 7)
        self.assertEqual([g[0] for g in got[1:]], [r["code"] for r in rows])
        an = got[4]
        self.assertEqual((an[0], an[1], an[2], an[3], an[5], an[6], an[7], an[9], an[10], an[11], an[13], an[15], an[18]),
                         ("AN001", "AN", "Name of A-A", "analysis", "DF001", "DF002", "F-TWO", 2, "22-20 11-10", "yes",
                          "proposed", DAY, "A-A"))

    def test_classes_and_readme_count_by_formula(self):
        classes = self.cells("Classes")
        self.assertEqual([c[0] for c in classes[1:]], [c for c, _ in ac.CLASSES])
        self.assertEqual(classes[2][3], "=COUNTIF(Register!$B$2:$B$7,A3)")
        self.assertEqual(classes[2][5], "=999-D3")
        self.assertEqual(classes[1][2], "what it must do")
        readme = {a: b for a, b in (row[:2] for row in self.cells("README"))}
        self.assertEqual(readme["Codes in the register"], "=COUNTA(Register!A2:A7)")
        self.assertEqual(readme["Node and information code pairs with a story"], "=COUNTA(Story!D2:D5)")
        self.assertEqual(readme["Direct links"], "=COUNTA(Links!A2:A9)")
        self.assertEqual(readme["Issue"], "0.0.1")
        self.assertEqual(readme["Date"], DAY)

    def test_story_and_links_sheets(self):
        story = self.cells("Story")
        self.assertEqual(story[1][:8], ["11-10", "First", "A", "040", "F-ONE", "node", "DF001 AN001", "AP001"])
        self.assertEqual(len(story), 5)
        self.assertTrue(story[1][8].startswith("=IF(G2="))
        self.assertIsNone(story[1][10])
        links = self.cells("Links")
        self.assertEqual(len(links), 9)
        self.assertEqual(links[1], ["11-10", "F-ONE", "041 040", "A", "need", None, "rule", "PRACTICE", None, "DF001", "Name of D-A", "n1"])
        self.assertEqual(links[-1][:5] + links[-1][9:], ["22-20", None, None, None, "evidence", "TS001", "Name of T-A", "evidence only"])

    def test_without_a_register_of_information_codes_the_view_says_not_checked(self):
        story, families = self.cells("Story"), self.cells("Families")
        self.assertEqual({row[11] for row in story[1:]}, {"not checked"})
        self.assertEqual({row[6] for row in families[1:]}, {"not checked"})
        readme = {a: b for a, b in (row[:2] for row in self.cells("README"))}
        self.assertTrue(readme["Pairs whose information code the register does not give as defined"].startswith("not checked"))

    def test_with_a_register_of_information_codes_the_view_shows_the_statuses(self):
        import openpyxl
        codes_path = os.path.join(self.dir.name, "ic.csv")
        with open(codes_path, "w", encoding="utf-8", newline="") as fh:
            fh.write("code,status\n040,defined\n041,\"defined, not for new projects\"\n")
        xlsx = os.path.join(self.dir.name, "view2.xlsx")
        with contextlib.redirect_stdout(io.StringIO()):
            status = ac.main(["apply", "--atlas", os.path.join(self.dir.name, "atlas.json"), "--date", DAY, "--info-codes", codes_path,
                              "--out", os.path.join(self.dir.name, "r2.csv"), "--xlsx", xlsx, "--issue", "0.0.1"])
        self.assertEqual(status, 1)
        wb = openpyxl.load_workbook(xlsx)
        story = [[c.value for c in row] for row in wb["Story"].iter_rows()]
        self.assertEqual([row[11] for row in story[1:]], ["defined", "defined, not for new projects", "not in the register", "defined"])
        families = [[c.value for c in row] for row in wb["Families"].iter_rows()]
        self.assertEqual([row[6] for row in families[1:]],
                         ["041: defined, not for new projects", "520: not in the register; 041: defined, not for new projects"])
        readme = {a: b for a, b in ([c.value for c in row][:2] for row in wb["README"].iter_rows())}
        self.assertEqual(readme["Pairs whose information code the register does not give as defined"],
                         '=COUNTA(Story!L2:L5)-COUNTIF(Story!L2:L5,"defined")')

    def test_every_cell_is_arial(self):
        for ws in self.wb:
            for row in ws.iter_rows():
                for c in row:
                    if c.value is not None:
                        self.assertEqual(c.font.name, "Arial", (ws.title, c.coordinate))


if __name__ == "__main__":
    unittest.main()
