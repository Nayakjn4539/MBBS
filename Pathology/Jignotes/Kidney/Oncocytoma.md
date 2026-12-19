---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 731
---
# Oncocytoma

### Overview of Renal Oncocytoma

Renal oncocytoma is a well-recognised benign epithelial tumour of the kidney. Because of its distinct morphologic characteristics, it is an important entity for students to differentiate from malignant renal neoplasms like renal cell carcinoma.

**Cell of Origin:** It specifically arises from the collecting ducts of the renal tubules.

> [!warning] Diagram Alert
> gross and microscopic appearance of renal oncocytoma showing mahogany brown tumor and cells with granular acidophilic cytoplasm

---

### Gross Pathology (Macroscopic Features)

When evaluating a gross specimen of a kidney with an oncocytoma, several key identifying features stand out:
*   **Capsule:** The tumour is typically a well-circumscribed and encapsulated tumour. 
*   **Size:** It can present in a highly variable size.
*   **Cut Surface:** The sectioned surface of the mass is strikingly **homogeneous**.
*   **Colour:** It has a highly characteristic **mahogany-brown colour** or **tan colour**. 

---

### Microscopic Pathology (Light Microscopy)

The cellular architecture of an oncocytoma is classically distinct under standard H&E staining:
1.  **Cell Shape:** The tumour cells are typically plump and swollen.
2.  **Cytoplasm:** They possess an abundant, finely granular, and deeply **acidophilic cytoplasm** (eosinophilic/pink appearance).
3.  **Nuclei:** The cells contain uniform, perfectly **round nuclei**.

---

### Ultrastructural Features (Electron Microscopy)

The use of electron microscopy provides the definitive reason for the classic pink, granular appearance seen on light microscopy:
*   **Organelles:** The cytoplasm is completely packed with numerous [[mitochondria]]. This dense accumulation of mitochondria is the hallmark ultrastructural feature of all oncocytomas.

---

### Quick Review Summary 

| Feature | Characteristic Finding |
| :--- | :--- |
| **Nature of Lesion** | Benign epithelial tumour |
| **Origin** | Collecting ducts |
| **Gross Appearance** | Encapsulated, homogeneous |
| **Gross Colour** | Mahogany-brown or tan |
| **Microscopic Cells** | Plump cells with round nuclei |
| **Cytoplasm** | Abundant, granular, and acidophilic |
| **Electron Microscopy** | Packed with numerous mitochondria |

---

### 💡 Mnemonic for Renal Oncocytoma

To remember the high-yield exam features of a renal oncocytoma, just remember: **"MAC's Brown M&Ms"**!

*   **M** = **M**itochondria (packed with them on EM)
*   **A** = **A**cidophilic (pink, granular cytoplasm)
*   **C** = **C**ollecting ducts (origin)
*   **Brown** = Mahogany-**brown** colour on gross section
*   **M** = **M**acroscopically homogeneous
*   **M** = **M**orphology shows plump cells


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
