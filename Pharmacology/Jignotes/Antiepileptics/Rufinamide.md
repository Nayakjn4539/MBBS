---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 427
---

# Rufinamide

**Rufinamide** is a novel triazole derivative that functions as an antiepileptic drug. It is structurally unrelated to other marketed antiseizure medications.

#### Mechanism of Action
*   **Primary Action:** Enhances the *slow inactivation* of voltage-gated sodium channels.
*   **Result:** Limits sustained repetitive firing of [[Action Potential|action potentials]], which is the characteristic firing pattern seen in focal seizures.
*   *Note:* While its effect on sodium channels is well-documented, the complete mechanism of action of the drug remains unclear.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of rufinamide on voltage-gated sodium channels and its effect on action potential firing

#### Pharmacokinetics
| Parameter | Feature |
| :--- | :--- |
| **Absorption** | Well absorbed via the oral route. Peak plasma concentrations are reached approximately 4 to 6 hours after oral administration. |
| **Distribution** | Exhibits low plasma protein binding. |
| **Metabolism** | Metabolized extensively by carboxylesterases rather than the classical cytochrome P450 pathway. |
| **Excretion** | Metabolic products are primarily excreted in the urine. |
| **Half-life ($t_{1/2}$)** | The elimination half-life is approximately 6 to 10 hours. |

#### Clinical Indications
*   **Primary Indication:** FDA-approved as an adjunctive treatment for seizures associated with Lennox-Gastaut syndrome.
*   **Target Population:** Approved for use in adults and children aged 4 years and older.
*   **Efficacy:** Effective against all seizure phenotypes commonly seen in Lennox-Gastaut syndrome.

#### Dosage and Administration
*   **Adults:**
    *   *Initial Dose:* 400 to 800 mg/day administered in two equal divided doses.
    *   *Titration:* Adjusted every other day by 10 mg/kg.
    *   *Maximum Dose:* Whichever is less between 45 mg/kg/day or 3200 mg/day (administered as up to 1600 mg twice daily).
*   **Children ($\ge$ 4 years):**
    *   *Initial Dose:* 10 mg/kg/day divided into two equal daily doses.
    *   *Maximum Dose:* Titrated up to the lesser of 45 mg/kg/day or 3200 mg/day.

#### Adverse Effects and Drug Interactions
*   **Cardiac Effects:** Characteristically causes a shortened [[QT interval]] on the electrocardiogram.
*   **Drug Interactions:** Despite lacking significant CYP450 metabolism, it possesses multiple [[drug interactions]] that require careful monitoring during polytherapy.

#### Mnemonic to Remember Rufinamide
**R-U-F-I-N**
*   **R**educes QT interval (a unique ECG effect).
*   **U**nrelated structurally to other AEDs (triazole derivative).
*   **F**or Lennox-Gastaut syndrome (adjunctive therapy).
*   **I**nactivates voltage-gated sodium channels (prolongs the slow inactivated state).
*   **N**on-CYP metabolism (primarily broken down by carboxylesterases).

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
