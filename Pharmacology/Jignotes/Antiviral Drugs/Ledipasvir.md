---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1114
---

# Ledipasvir

Ledipasvir is a direct-acting antiviral (DAA) medication utilized almost exclusively in combination therapy for the eradication of the [[Hepatitis C|Hepatitis C virus]] (HCV). It belongs to a specific class of drugs known as NS5A replication complex inhibitors.

> [!warning] Diagram Alert
> mechanism of action of NS5A inhibitors blocking the membranous web formation in HCV replication

#### Mechanism of Action
*   **Target:** Ledipasvir selectively targets and inhibits NS5A, a critical non-structural viral protein. 
*   **Replication Blockade:** The NS5A protein typically works in tandem with the NS4B protein to form a membranous web inside the host cell. This web serves as an essential platform for HCV RNA replication and viral assembly. 
*   **Result:** By inhibiting NS5A, ledipasvir disrupts the formation of this replication complex, thereby halting viral replication and assembly.

#### Therapeutic Uses and Administration
*   **Primary Indication:** Treatment of Hepatitis C.
*   **Formulation:** It is not used as monotherapy. It is co-formulated as a once-daily, fixed-dose combination tablet containing 90 mg of ledipasvir and 400 mg of [[sofosbuvir]] (referred to as LDV/SOF).
*   **Administration:** The LDV/SOF tablet is administered once daily and can be taken without regard to meals, as a high-fat meal does not significantly alter its concentration.

#### Pharmacokinetics (ADME)
| Parameter | Characteristic Details |
| :--- | :--- |
| **Absorption** | Highly dependent on an acidic gastric pH. |
| **Distribution** | Extensively bound to human [[plasma proteins]] (>99.8%). |
| **Metabolism** | Approximately 30% is metabolized via currently uncertain biochemical pathways. |
| **Excretion** | Primarily eliminated as unchanged parent drug in the feces. |
| **Half-life (t1/2)** | Extremely long terminal half-life of approximately 47 hours. |
| **Organ Impairment** | The pharmacokinetics of ledipasvir alone are not significantly altered by hepatic or renal impairment. However, the combination formulation (LDV/SOF) should **not** be used in patients with an estimated glomerular filtration rate (eGFR) of less than 30 mL/min/1.73 m². |

#### Significant Drug Interactions: Acid-Reducing Agents
Because the absorption of ledipasvir requires an acidic environment, drugs that alter the gastric pH pose a major interaction risk:
*   **Offending Agents:** Antacids, [[H2 receptor antagonists]], and proton-pump inhibitors (PPIs) all raise gastric pH, which drastically reduces the bioavailability and therapeutic efficacy of ledipasvir.
*   **Clinical Management:** 
    *   Patients should ideally discontinue proton-pump inhibitors during HCV therapy. 
    *   If a [[Childhood Immunization Programme|PPI]] is absolutely necessary, it must be taken simultaneously with the ledipasvir-containing regimen under strictly *fasted conditions*. This ensures the gastric pH is at its lowest possible point during drug administration, allowing for adequate absorption.

> **Mnemonic for Ledipasvir Interactions:** 
> **LED**ipasvir demands a **LED** (Low Environmental p**H** Demand).
> Avoid PPIs and antacids to keep the stomach acid high!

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
