---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1267
---

# Cytarabine

### Overview & Chemistry
Cytarabine, also widely known as cytosine arabinoside or Ara-C, is an antineoplastic agent belonging to the antimetabolite class of drugs. It acts as a structural analog of the pyrimidine base cytosine (specifically 1-β-d-arabinofuranosyl-cytosine), thereby disrupting nucleic acid synthesis in rapidly proliferating cancer cells.

### Clinical Indications
Cytarabine is utilized in the management of specific hematological malignancies:
*   **[[Acute Myeloid Leukemia]] (AML):** It is a cornerstone medication for induction regimens in AML. It is frequently combined with anthracyclines and related agents, such as [[idarubicin]] or [[mitoxantrone]] (e.g., induction regimens utilizing 12 mg/m²/day for 3 days alongside cytarabine). 
*   **Lymphomatous Meningitis:** A specialized liposomal preparation of cytarabine is available specifically for intrathecal administration to treat this condition.

> [!warning] Diagram Alert
> flowchart showing the clinical indications of cytarabine for AML and lymphomatous meningitis along with its major dose-limiting cerebellar toxicities

### Pharmacokinetics & Administration
Proper handling and patient-specific adjustments are highly critical for cytarabine:
*   **Routes of Administration:** It is primarily administered intravenously (IV) or intrathecally (IT).
*   **IV Stability:** The prepared IV solution of cytarabine is notably unstable, with a strict stability limit of only 60 minutes.
*   **Renal Considerations:** Dose adjustments are mandatory in patients with renal impairment to prevent dangerous systemic accumulation and profound toxicity.

### Adverse Effects & Toxicities
Because of its interference with cellular division and neuronal stability, cytarabine presents with specific dose-limiting adverse profiles:
*   **Cerebellar Toxicity:** A hallmark and highly tested adverse effect of cytarabine is toxicity to the cerebellum. Patients typically present with characteristic ataxia and dysarthria.
*   **Neurologic Toxicities:** Can be profound and severe, particularly when the drug is administered via the intrathecal route.

### Summary of Cytarabine Profile

| Feature | Pharmacological & Clinical Detail |
| :--- | :--- |
| **Alternative Names** | Ara-C, cytosine arabinoside |
| **Drug Classification** | Antimetabolite |
| **Primary Disease Targets** | Acute myeloid leukemia (AML), Lymphomatous meningitis |
| **Major Neurological Toxicity** | Cerebellar toxicity (presents as ataxia and dysarthria) |
| **Preparation Stability** | Extremely short; prepared IV drug is stable for only 60 minutes |
| **Dosing Adjustments** | Must be adjusted in renal impairment |

### Mnemonic for Cytarabine (Ara-C)
To easily recall the core characteristics of this drug, remember **ARA-C**:
*   **A**taxia (Cerebellar toxicity)
*   **R**enal impairment requires dose adjustment
*   **A**cute Myeloid Leukemia (AML) indication
*   **C**ytosine arabinoside

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
