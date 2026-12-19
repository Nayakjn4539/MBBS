---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 880
---

# Thyroxine-Binding Globulin

### Thyroxine-Binding Globulin (TBG)

**Overview and Synthesis**
* **Thyroxine-binding globulin (TBG)** is the principal transport protein responsible for carrying [[thyroid hormones]] within the blood circulation.
* It is a specific glycoprotein synthesized primarily in the liver. 

**Binding Capacity and Distribution**
* More than 99.5% of circulating [[thyroxine]] (T4) and [[triiodothyronine]] (T3) travel in the plasma bound to [[plasma proteins]].
* Each TBG molecule is designed to bind exactly one molecule of T4 or T3. 

| Transport Protein | Percentage of Bound Thyroid Hormone |
| :--- | :--- |
| **Thyroxine-binding globulin (TBG)** | ~ 70% |
| **[[Albumin]]** | 15% - 20% |
| **Transthyretin (TTR)** | 10% - 15% |
| **[[Lipoproteins]]** | ~ 3% |

> [!warning] Diagram Alert
> Pie chart demonstrating the percentage distribution of circulating thyroid hormones bound to TBG, Albumin, Transthyretin, and Lipoproteins in the blood

**Physiological Significance of Protein Binding**
* **Biological Activity:** Only the unbound or **free hormones** (free T4 and free T3) are biologically active and capable of entering target cells to exert their metabolic effects.
* **Feedback Regulation:** It is the free fraction of the thyroid hormones that is responsible for exerting negative feedback on the hypothalamo-pituitary axis to reduce the secretion of [[thyroid-stimulating hormone]] (TSH).
* **Reservoir Function:** By remaining largely bound to TBG and other proteins, the hormones form a large circulating reservoir. This buffering effect prevents rapid fluctuations in plasma levels of free hormones, ensures a continuous supply to the tissues, and protects the hormones from premature metabolic degradation and renal excretion.
* **Clinical Measurement:** The measurement of Protein bound Iodine normally ranges from 4 to 8 Âµg/dL, and this parameter increases significantly in states of[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]].

**Mnemonic**
*To remember the major plasma proteins that bind thyroid hormones in descending order of their capacity:*
**T**hyroid **A**lways **T**ravels **L**inked
* **T** = **TBG** (Thyroxine-binding globulin) (~70%)
* **A** = **Albumin** (15-20%)
* **T** = **Transthyretin** (10-15%)
* **L** = **Lipoproteins** (~3%)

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
