---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1240
---

# Altretamine

### Altretamine (Hexamethyl Melamine)

Altretamine, chemically known as hexamethyl melamine (HMA), is an orally active anticancer drug classified under the ethyleneimines and methylmelamines subclass of [[alkylating agents]]. 

#### Mechanism of Action
*   **Alkylating Activity**: Altretamine exerts its cytotoxicity by alkylating both [[DNA]] and [[Protein|proteins]] within the cell. 
*   **Cellular Impact**: The structural damage and cross-linking caused by alkylation disrupt cellular replication and function, ultimately leading to the death of [[Molecualr Basis of Cancer|cancer cells]].

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of DNA and protein alkylation by altretamine leading to apoptosis in a cancer cell

#### Therapeutic Indications
*   **[[Ovarian Cancer]]**: The primary indication for altretamine is as a palliative treatment for recurrent ovarian carcinoma. 

#### Adverse Effects and Toxicities
The clinical utility of altretamine is often constrained by its toxicity profile. The major adverse effects include:

| Organ System / Category | Specific Adverse Effects | Clinical Notes |
| :--- | :--- | :--- |
| **Renal System** | Kidney dysfunction | This is the major **dose-limiting toxicity** of the drug. Regular monitoring of [[Renal Function Tests\|renal function]] is required. |
| **Hematological System** | Bone marrow depression | Leads to typical myelosuppressive complications (e.g., increased risk of infections, bleeding). |
| **[[Central Nervous System]] (CNS)** | Mental confusion, hallucinations, ataxia | Can present as significant cognitive and motor disturbances. |
| **[[Peripheral Nervous System]] (PNS)**| Peripheral neuritis | Patients may experience numbness, tingling, and pain in the extremities. |

#### Dosage and Administration
*   **Route**: Oral.
*   **Standard Dose**: 260 mg/mÂ²/day.
*   **Schedule**: Administered in 4 divided doses daily for a duration of 2 to 3 weeks.
*   **Available Formulations**: 50 mg capsules (e.g., Trade name: *CANTRET*).

#### Mnemonic for Altretamine
To remember the key indications and toxicities, use the mnemonic **ALTRET**:
*   **A**taxia (Neurological toxicity)
*   **L**eukopenia / Low blood counts (Bone marrow depression)
*   **T**oxic to the kidneys (Dose-limiting kidney dysfunction)
*   **R**ecurrent ovarian carcinoma (Primary indication)
*   **E**rratic mind (Mental confusion and hallucinations)
*   **T**ingling / Tremors (Peripheral neuritis)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
