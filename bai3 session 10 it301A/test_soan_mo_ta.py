from soan_mo_ta import DescriptionEditor


def test_undo_khi_chua_viet():
    ed = DescriptionEditor()
    ed.undo()
    assert ed.text() == ""
    assert ed.undo_stack == []
    assert ed.redo_stack == []


def test_redo_khi_chua_hoan_tac():
    ed = DescriptionEditor()
    ed.write("A")
    ed.write("B")
    ed.redo()
    assert ed.text() == "A B"
    assert ed.redo_stack == []


def test_hoan_tac_het_roi_lam_lai_het():
    ed = DescriptionEditor()
    ed.write("A")
    ed.write("B")

    ed.undo()
    assert ed.text() == "A"
    ed.undo()
    assert ed.text() == ""
    ed.undo()
    assert ed.text() == ""

    ed.redo()
    assert ed.text() == "A"
    ed.redo()
    assert ed.text() == "A B"
    ed.redo()
    assert ed.text() == "A B"


def test_viet_moi_xen_giua_xoa_redo():
    ed = DescriptionEditor()
    ed.write("A")
    ed.write("B")
    ed.undo()
    assert ed.text() == "A"

    ed.write("C")
    assert ed.text() == "A C"
    assert ed.redo_stack == []

    ed.redo()
    assert ed.text() == "A C"