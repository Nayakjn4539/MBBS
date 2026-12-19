---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 819
---

# Transitional Cell Tumours of Ovary

### Classification and Origin
*   Transitional cell tumours, also widely known as Brenner tumours, are classified under the category of surface epithelial tumours of the ovary. 
*   These ovarian tumours are derived from the transformation of the coelomic epithelium that forms the surface lining of the ovary.
*   Based on their clinical and histological aggressiveness, they are subdivided into three categories: benign, borderline (atypical proliferating), and malignant. 
*   They typically occur in adults, similar to the majority of other surface epithelial-stromal ovarian tumours.

### Clinical and Gross Features
*   **Behavior:** The vast majority of Brenner tumours are benign.
*   **Laterality:** They present characteristically as a unilateral lesion (U/L tumor).
*   **Gross Appearance:** Macroscopically, they typically form a solid tumour mass. 

### Microscopic Pathology
*   **Architecture:** The hallmark histological feature is the presence of well-defined nests of bladder-like epithelium or transitional epithelium.
*   **Cytology:** The individual tumour cells within these nests characteristically display coffee bean nuclei. 
*   These distinctive coffee bean nuclei are characterized by a prominent longitudinal groove running down the center of the nucleus, giving them the exact appearance of a coffee bean.

> [!warning] Diagram Alert
> microscopic appearance of brenner tumour showing nests of transitional epithelium with prominent coffee bean nuclei containing longitudinal grooves

### Summary Table

| Feature | Characteristic Finding |
| :--- | :--- |
| **Tumour Category** | Surface epithelial tumours |
| **Common Laterality** | Unilateral (U/L tumor) |
| **Gross Pathology** | Solid ovarian mass |
| **Epithelium Type** | Nests of transitional epithelium / bladder-like epithelium |
| **Diagnostic Nuclei** | Coffee bean nuclei showing a longitudinal groove |

### Mnemonic
To easily recall the core features of Brenner tumours during exams, use the mnemonic **BRENNER**:
*   **B**enign behavior (most common).
*   **R**esembles transitional epithelium (urinary bladder-like).
*   **E**pithelial nests.
*   **N**uclei feature a central longitudinal groove.
*   **N**uclei look just like coffee beans (coffee bean nuclei).
*   **E**manates from the ovarian surface epithelium.
*   **R**arely bilateral (presents as a unilateral or U/L tumor).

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
