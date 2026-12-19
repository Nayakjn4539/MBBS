---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 35
---

# Mesosomes

**Definition:**
Mesosomes are vesicular, convoluted, or multilaminated structures formed by the localized invagination of the bacterial [[plasma membrane]] into the [[cytoplasm]]. 

**Key Characteristics:**
* **Composition:** They are essentially intricate infoldings of the cell membrane extending into the cytoplasmic matrix.
* **Prevalence:** They are significantly more prominent and frequently observed in **Gram-positive bacteria** than in Gram-negative bacteria.
* **Functional Analogy:** Since bacteria lack membrane-bound organelles, mesosomes functionally compensate for this by acting analogously to the **[[mitochondria]]** of eukaryotes. 

> [!warning] Diagram Alert
> schematic drawing of a bacterial cell highlighting the inward folding and convoluted, vesicular structures of the plasma membrane forming both septal and lateral mesosomes

### **Types and Functions of Mesosomes**

Based on their location and physiological roles, mesosomes are principally classified into two distinct types:

| Type of Mesosome | Characteristics and Primary Functions |
| :--- | :--- |
| **Septal mesosomes** | • Attached to the bacterial chromosome. <br> • Primarily involved in **cross-wall formation** (septum formation) during bacterial cell division. <br> • Assists in the proper segregation of the replicated bacterial DNA into daughter cells. |
| **Lateral mesosomes** | • Located peripherally along the cell membrane.<br> • Highly enriched with **respiratory enzymes**. <br> • Serve as the primary site for bacterial cellular respiration and energy production. |

### **Mnemonic for Mesosome Functions**
**"R & R"**
* **R**espiration (Energy production via respiratory enzymes in Lateral mesosomes)
* **R**eproduction (Assists in bacterial cell division and chromosome segregation via Septal mesosomes)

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
