---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 800
---

# Droperidol

**Drug Class:** Butyrophenone / Neuroleptic agent / Antiemetic agent.

#### Clinical Uses and Indications
*   **Postoperative nausea and vomiting (PONV):** Droperidol is primarily utilized for the prevention and treatment of PONV.
*   **Neuroleptanalgesia:** It is historically and concurrently used in combination with the potent opioid [[fentanyl]] to produce a state of conscious sedation and intense [[analgesia]] without complete loss of consciousness. 

#### Dosage and Administration
| Indication | Route | Standard Dosage | Administration Notes |
| :--- | :--- | :--- | :--- |
| **PONV Prevention** | Intravenous (IV) | 0.625 mg to 1.25 mg | Administered as a single dose at the end of surgery. |
| **Neuroleptanalgesia** | Intravenous (IV) | Fixed combination: 2.5 mg droperidol + 0.05 mg fentanyl per ml | Typically administered as a 5 ml dose over a 10-minute period. |

#### Adverse Effects and Safety Profile
The clinical use of droperidol has declined significantly due to the issuance of black box warnings concerning its toxicity at higher doses. However, evidence suggests that the risks associated with the lower doses used specifically to treat PONV appear to be low. 

The major adverse effects associated with droperidol include:
*   **QT prolongation:** A significant cardiovascular risk that can lead to potentially fatal arrhythmias.
*   **Extrapyramidal symptoms (EPS):** Motor disturbances resulting from central dopamine blockade.
*   **Neuroleptic malignant syndrome (NMS):** A rare but life-threatening neurological and autonomic reaction.
*   **[[Sedation]]:** A common and expected effect, which is actively utilized in neuroleptanalgesia protocols.
*   **Hypotension:** A notable cardiovascular side effect.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of droperidol in the chemoreceptor trigger zone (CTZ) to prevent PONV, alongside pathways triggering adverse effects like EPS and QT prolongation

#### Mnemonic for Droperidol's Adverse Effects
To remember the critical side effects of Droperidol, use the mnemonic **"DROP"**:
*   **D** - Dopamine receptor blockade (leads to **Extrapyramidal symptoms** and **Neuroleptic malignant syndrome**)
*   **R** - Reduced blood pressure (**Hypotension**)
*   **O** - Over-sedation (**Sedation**)
*   **P** - Prolonged QT interval (**QT prolongation**)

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
