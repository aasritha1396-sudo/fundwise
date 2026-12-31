// Data types and input checks for the analysis panel.
interface BudgetRow { department: string; initiative: string; allocated: number; spent: number; }

function validateRows(rows: BudgetRow[]): BudgetRow[] {
  return rows.filter(r => r.department !== "" && r.initiative !== "" &&
    Number.isFinite(r.allocated) && r.allocated >= 0 && Number.isFinite(r.spent) && r.spent >= 0);
}
