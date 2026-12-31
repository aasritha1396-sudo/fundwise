function validateRows(rows) {
    return rows.filter(r => r.department !== "" && r.initiative !== "" &&
        Number.isFinite(r.allocated) && r.allocated >= 0 && Number.isFinite(r.spent) && r.spent >= 0);
}
