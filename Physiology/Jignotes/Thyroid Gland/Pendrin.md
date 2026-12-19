---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 873
---

# Pendrin

### **Overview of Pendrin**
Pendrin is a highly specific, transmembrane anion transporter protein primarily involved in the synthesis of [[thyroid hormones]]. It plays a critical role in the transport of iodide (I⁻) during the critical stages of thyroid hormone biosynthesis.

### **Localization**
*   **Primary Site:** It is located on the **apical membrane** (or apical surface) of the thyroid follicular cells (thyrocytes).
*   **Secondary Site:** It is also significantly expressed in the [[inner ear]]. 

### **Mechanism of Action**
*   **Anion Exchanger:** Pendrin functions primarily as a **chloride-iodide exchanger** (Cl⁻/I⁻ counter-transporter).
*   **Direction of Transport:** It actively transports iodide *out* of the thyroid follicular cells and *into* the lumen of the [[thyroid follicle]] (the colloid), while simultaneously transporting chloride into the cell. 
*   **Role in Biosynthesis:** Once iodide reaches the colloid via pendrin, it is rapidly oxidized by [[thyroid peroxidase]] to form [[iodine]]. This iodine is then bound to [[tyrosine]] residues on the [[thyroglobulin]] molecule, a vital step known as the **organification of iodine**.

> [!warning] Diagram Alert
> A cellular diagram of a thyroid follicular cell showing the basolateral membrane with the Sodium-Iodide Symporter (NIS) bringing iodide into the cell from the blood, and the apical membrane with Pendrin transporting iodide out of the cell into the follicular colloid space.

### **Comparison of Major Thyroid Iodide Transporters**

| Feature | [[Sodium-Iodide Symporter]] (NIS) | Pendrin |
| :--- | :--- | :--- |
| **Location on Thyrocyte** | Basolateral membrane | Apical membrane |
| **Mechanism of Transport** | Secondary active transport (Na⁺/I⁻ symport) | Anion exchange (Cl⁻/I⁻ antiport) |
| **Direction of Iodide Flow** | From the bloodstream into the thyrocyte | From the thyrocyte into the colloid |
| **Defect/Mutation Consequence** | Iodide trapping defect | Pendred Syndrome |

### **Applied Physiology: Pendred Syndrome**
Mutation of the pendrin gene leads to an autosomal recessive disorder known as **Pendred syndrome**. Because of the dual location of the pendrin protein, this clinical syndrome affects both the thyroid gland and the auditory system.

**Key Features of Pendred Syndrome:**
1.  **Defective Organification:** The inability to transport iodide into the colloid impairs the organification of iodine, dropping the synthesis of [[thyroxine]] (T4) and [[triiodothyronine]] (T3).
2.  **[[Goiter]]:** Decreased thyroid hormones reduce negative feedback on the anterior pituitary, causing elevated levels of [[thyroid-stimulating hormone]] (TSH). The constant TSH stimulation leads to hypertrophy and hyperplasia of the thyroid gland (goiter).
3.  **[[Sensorineural Deafness]]:** Because pendrin is also crucial for maintaining the ionic composition of endolymph in the inner ear, its absence leads to congenital hearing loss.

> **Mnemonic for Pendred Syndrome:**
> **PEND**red:
> **P**endrin mutation
> **E**ar (**sensorineural deafness**)
> **N**eck (**goiter**)
> **D**efect in organification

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
