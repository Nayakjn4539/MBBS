---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 478
---
# Thymic Hyperplasia

### Definition
Thymic hyperplasia refers to the enlargement of the [[thymus]] or its failure to naturally involute (shrink) as a person ages. 

### Pathological Features
*   **Thymic follicular hyperplasia**: The term "thymic hyperplasia" is somewhat misleading, as it usually applies to the appearance of prominent B-cell germinal centers within the thymic medulla. 
*   In a normal thymus, these B-cell follicles are present in only very small, inconspicuous numbers. 
*   The presence of abundant, hyperplastic follicles represents an abnormal immunologic state or chronic inflammatory reaction.

> [!warning] Diagram Alert
> Microscopic comparison showing a normal thymus devoid of prominent follicles versus thymic follicular hyperplasia with multiple, prominent B-cell germinal centers located within the thymic medulla

### Etiology and Associated Conditions
Thymic hyperplasia is closely linked to various chronic inflammatory states and autoimmune disorders. 

*   **[[Myasthenia gravis]]**: This is the **most common cause** of thymic follicular hyperplasia. It is encountered in **65% to 75%** of all cases of myasthenia gravis.
*   **Other Associated Conditions**:
    *   [[adrenocortical hypofunction - Addison's disease|Addison's disease]]
    *   [[Graves Disease|Graves' disease]]
    *   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]
    *   [[Systemic lupus erythematosus]] (SLE)
    *   [[Scleroderma]]
    *   Cirrhosis of liver

### Mnemonic for Associated Conditions
To remember the diseases most commonly associated with thymic hyperplasia, use the mnemonic **"MAGS RC"**:
*   **M** - **Myasthenia gravis** (Most common!)
*   **A** - **Addison's disease**
*   **G** - **Graves' disease**
*   **S** - **Systemic lupus erythematosus** (SLE) & **Scleroderma**
*   **R** - **Rheumatoid arthritis**
*   **C** - **Cirrhosis of liver**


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
