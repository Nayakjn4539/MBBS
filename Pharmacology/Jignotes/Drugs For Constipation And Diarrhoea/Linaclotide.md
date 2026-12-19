---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 845
---

# Linaclotide

Linaclotide is a 14-amino acid peptide agonist that functions as a chloride secretory agent and laxative within the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. Structurally, it is a synthetic analog of a heat-stable bacterial toxin that pathologically causes diarrhea. 

#### Mechanism of Action

> [!warning] Diagram Alert
> Flowchart illustrating Linaclotide binding to GC-C receptors, increasing intracellular cGMP, opening CFTR channels, and causing chloride and water secretion into the intestinal lumen

The mechanism of linaclotide involves a localized action within the gut to promote fluid secretion and reduce pain sensations. It acts through the following sequence:
1. **Receptor Activation:** Linaclotide binds to and acts as an agonist of the C isoform of membrane-spanning guanyl cyclase (GC-C) located on the intestinal epithelium. Under normal physiological conditions, this receptor is activated by the endogenous peptides guanylin and uroguanylin.
2. **Second Messenger Generation:** Activation of the GC-C receptor results in the increased intracellular synthesis of cyclic GMP (cGMP).
3. **Ion Channel Activation:** The elevated levels of cGMP activate the CFTR (cystic fibrosis transmembrane conductance regulator) channels. 
4. **Fluid Secretion and Motility:** The opening of CFTR channels enhances chloride secretion and bicarbonate secretion into the intestinal lumen. This creates an osmotic gradient that draws water into the lumen (water secretion), softening the stool and enhancing intestinal motility.
5. **Analgesic Effect:** A portion of the synthesized cellular cGMP is exported outside the cells, where it acts on the primary afferent nerves innervating the gastrointestinal tract. This action dampens nerve sensitivity and successfully reduces [[visceral pain]].

#### Pharmacological Effects and Clinical Utility

Because of its dual action on bowel habits and sensory nerves, linaclotide is highly effective for conditions characterized by impaired bowel movements accompanied by abdominal discomfort.

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Secretory agent / Laxative / Chloride secretory agent |
| **Primary Indication** | Pharmacological treatment of [[constipation]] and associated bowel motility disorders |
| **Key Clinical Benefits** | Simultaneously accelerates GI transit (relieving constipation) and reduces visceral pain |

#### Mnemonic for Linaclotide

To easily recall the mechanism and effects of linaclotide, remember the acronym **LINAC**:
* **L** - Laxative action
* **I** - Increases intestinal motility
* **N** - Nerves affected (reduces visceral pain)
* **A** - Activates GC-C (membrane-spanning guanyl cyclase)
* **C** - cGMP levels rise $\rightarrow$ CFTR channels open $\rightarrow$ Chloride secretion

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
