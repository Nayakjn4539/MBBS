---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 472
---

# Zotepine

**Classification**
* Categorized as an Atypical antipsychotic (second-generation antipsychotic) agent.

**Mechanism of Action**
* Produces its pharmacological effects by acting on multiple receptor systems. It possesses blocking activities at:
  * Dopamine D2 receptor and Dopamine D1 receptor
  * 5-HT2 receptor
  * Alpha-1 adrenergic receptor
  * Histamine H1 receptor
* Additionally, it acts by inhibiting the reuptake of [[Norepinephrine|noradrenaline]] (NA).

**Clinical Efficacy and Uses**
* Like other drugs in its class, it is used in the treatment of [[schizophrenia]].
* It effectively benefits both the positive symptoms and negative symptoms of schizophrenia.
* When compared to other antipsychotics, it is rated to be less effective than [[clozapine]].

**Adverse Effects**
* **Extrapyramidal side effects (EPS)**: The risk of EPS is less prominent than that seen with typical neuroleptics, but it is higher than the risk associated with clozapine.
* **Endocrine**: It is known to produce[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]].
* **Neurological**: It lowers the seizure threshold, making patients more susceptible to seizures.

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
