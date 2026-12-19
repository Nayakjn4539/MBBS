---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1300
---

# Nilotinib

#### Overview and Classification
* **Drug Class:** Second-generation tyrosine kinase inhibitor (TKI).
* **Molecular Target:** bcr-abl tyrosine kinase.

#### Mechanism of Action
* Nilotinib acts by targeting and inhibiting the bcr-abl kinase signaling pathway.
* The bcr-abl tyrosine kinase is an abnormal, constitutively active [[fusion protein]] expressed in the malignant cells of [[chronic myeloid leukemia]] (CML). This mutated kinase is responsible for driving the uncontrolled cellular division and proliferation characteristic of the disease.
* By specifically inhibiting this [[BCR-ABL Tyrosine Kinase Inhibitors|tyrosine kinase]], nilotinib halts the proliferation of the leukemic cells.

#### Clinical Indications
* **Chronic Myeloid Leukemia (CML):** Nilotinib is a major therapeutic agent used in the management of CML.
* **Line of Therapy:** It is predominantly indicated as a second-line treatment when a patient exhibits "no response" (clinical failure or resistance) to the first-generation drug, [[imatinib]]. 

> [!warning] Diagram Alert
> Flowchart showing the stepwise pharmacotherapy of Chronic Myeloid Leukemia, transitioning from first-generation TKIs to second-generation TKIs like Nilotinib upon treatment failure

#### Related bcr-abl Tyrosine Kinase Inhibitors
Understanding where nilotinib fits into the broader spectrum of CML treatment is crucial for exam purposes. Below is the hierarchy of drugs targeting the bcr-abl mutation:

| Generation / Category | Representative Drugs | Clinical Notes |
| :--- | :--- | :--- |
| **First Generation** | Imatinib | The standard *Drug of Choice (DOC)* for initial therapy. |
| **Second Generation** | Nilotinib, [[Dasatinib]] | Used primarily when there is no response to first-generation agents. |
| **Other / Later Generations** | Bosutinib, Ponatinib | Ponatinib is specifically indicated for cases involving the *T315I mutation* in the enzymatic site. |
| **Allosteric Inhibitors** | Asciminib | Inhibits the bcr-abl protein by binding to an *allosteric site* rather than the standard enzymatic site. |

*(Note: For patients failing multiple lines of standard tyrosine kinase inhibitor therapy, other agents like omacetaxine—which directly inhibits the bcr-abl protein—may be utilized.)*

**Mnemonic for BCR-ABL Inhibitors in CML:**
**"I D**o **N**ot **B**elieve **P**harmacology is **A**wful!"
* **I** - Imatinib (1st gen)
* **D** - Dasatinib (2nd gen)
* **N** - Nilotinib (2nd gen)
* **B** - Bosutinib
* **P** - Ponatinib (For T315I mutation)
* **A** - Asciminib (Allosteric site)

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
