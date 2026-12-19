---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1299
---

# Dasatinib

### Drug Classification
* **Class:** Second-generation tyrosine kinase inhibitor (TKI).
* **Primary Target:** BCR-ABL tyrosine kinase.

### Mechanism of Action
* Dasatinib specifically targets and blocks the BCR-ABL kinase enzyme, an abnormal protein that drives the uncontrolled cellular proliferation characteristic of certain malignancies.
* **Binding Characteristics:** The first-generation TKI, [[imatinib]], acts by binding to and fixing the BCR-ABL kinase enzyme exclusively in its *inactive* state. In contrast, dasatinib has the unique ability to bind to **both the active and inactive states** of the enzyme.
* **Potency:** It is a substantially more potent inhibitor than its predecessors, requiring a much lower concentration to achieve enzyme inhibition (it possesses a lower IC50 value).

> [!warning] Diagram Alert
> molecular interaction showing dasatinib binding to both the active and inactive conformations of the bcr-abl tyrosine kinase enzyme

### Clinical Indications
* **[[Chronic Myeloid Leukemia]] (CML):** Dasatinib is primarily indicated for patients with CML who exhibit no response, therapeutic failure, or clinical resistance to first-line therapies.
* It functions as a critical second-generation rescue therapy in the stepwise management of [[leukemia]].

### Treatment Hierarchy for Chronic Myeloid Leukemia
| Line of Therapy | Drug Generation | Preferred Agents |
| :--- | :--- | :--- |
| **First-Line** | First Generation | Imatinib |
| **Second-Line** (If no response or resistance occurs) | Second Generation | **Dasatinib**, [[Nilotinib]] |
| **Advanced/Refractory** | Third/Fourth Generation | Ponatinib (specifically for T315I mutation), Asciminib |

### Mnemonic for Quick Recall
**Mnemonic:** **D-A-S-A**
* **D**ual binding: Binds to both the *active* and *inactive* states of the target enzyme.
* **A**dvanced/Resistant CML: Used specifically when patients have no response to initial imatinib therapy.
* **S**econd-generation tyrosine kinase inhibitor.
* **A**BL-BCR target: Acts by directly inhibiting the BCR-ABL tyrosine kinase.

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
