---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 664
---

# Ectopic Pancreas

### Ectopic Pancreas (Pancreatic Choristoma)

**Definition and Pathogenesis**
*   An ectopic pancreas is a classic example of a choristoma. 
*   A choristoma is defined as an ectopic island of normal tissue, also known as a heterotopic rest, situated in an abnormal anatomical site.
*   It represents a congenital anomaly rather than a true neoplastic growth.
*   The lesion typically presents as a small nodular mass of normally organized pancreatic tissue displaced during embryonic development.

> [!warning] Diagram Alert
> Anatomical diagram of the upper gastrointestinal tract highlighting the common submucosal locations of ectopic pancreatic rests within the stomach, duodenum, and small intestine

**Common Locations**
When pancreatic tissue develops ectopically, it is predominantly found within the gastrointestinal tract. The specific sites where these nodular masses are most commonly located include the submucosa of the:
1. **Stomach**
2. **Duodenum**
3. **[[Parts of GI System|Small intestine]]**

**Mnemonic**
To easily remember the common submucosal locations of an ectopic pancreas, remember the acronym **SDS** (Sites of Displaced Secretions):
*   **S**tomach
*   **D**uodenum
*   **S**mall Intestine

**Pathological Context: Choristoma vs. Hamartoma**
To fully understand the nature of an ectopic pancreas, it is essential to distinguish a choristoma from a hamartoma (both are non-neoplastic developmental anomalies).

| Feature | Choristoma (e.g., Ectopic Pancreas) | Hamartoma |
| :--- | :--- | :--- |
| **Definition** | An ectopic island of *normal tissue* located in an *abnormal site*. | A disorganized mass of benign-appearing cells *indigenous* to the particular site. |
| **Organization** | Normally organized tissue structure. | Disorganized tissue mass. |
| **Classic Example** | Pancreatic tissue in the submucosa of the stomach or bowel. | Pulmonary chondroid hamartoma (disorganized cartilage, bronchi, and vessels native to the lung). |

*(Note: Further detailed clinical presentations, functional status, or histological complications of ectopic pancreas are not represented in the provided sources. Independent verification of external clinical texts may be required for aspects like local inflammation or enzymatic secretion by these rests.)*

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
