---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 847
---


# Insulin-like Growth Factors (IGFs)

Insulin-like Growth Factors (also known as Somatomedins) are multifunctional polypeptide hormones that structurally and functionally resemble [[Proinsulin]]. They primarily mediate the anabolic and growth-promoting effects of [[Growth Hormone]] (GH) originating from the Anterior Pituitary gland. 

### Key Types of IGFs
There are two principal hormones in this family:
*   **IGF-I**: Also known as **Somatomedin C**. It is the major form produced in most adult tissues and mediates GH-dependent growth after birth.
*   **IGF-II**: Also known as **Multiplication-stimulating activity** (MSA). It is the major form produced in the fetus and regulates fetal and placental growth independent of Growth Hormone.

### Production and Circulation
*   **Source:** The Liver is the predominant source of the circulating endocrine pool of IGF-I. It is also produced in many extrahepatic tissues (e.g., Bone, Cartilage) where it exerts *autocrine* and *paracrine* effects.
*   **Binding Proteins:** Unlike [[Insulin]], IGFs circulate in the plasma bound to highly specific Insulin-like growth factor-binding proteins (IGFBPs), most notably IGFBP-3.
*   **Ternary Complex**: In the circulation, IGFs often form a large ternary complex with IGFBP-3 and an Acid-labile subunit (ALS), which significantly prolongs their half-life and stability compared to insulin.

> [!warning] Diagram Alert
> Diagram showing the Growth Hormone-IGF axis, illustrating GH release from the anterior pituitary stimulating the liver to produce IGF-1, which then binds to IGFBP-3 and ALS in the circulation to act on target tissues like bone and muscle

### Receptors and Mechanism of Action
IGFs exert their cellular effects through specific membrane receptors, but they also exhibit receptor cross-reactivity with the Insulin receptor. In high concentrations, IGFs can mimic the metabolic actions of Insulin.

1.  **Type I IGF Receptor**:
    *   Structurally similar to the Insulin Receptor and Epidermal Growth Factor Receptor (EGF).
    *   Contains intrinsic **Tyrosine Kinase** activity.
    *   Binds both IGF-I and IGF-II.
    *   Mediates the majority of the growth-promoting and metabolic signals.
2.  **Type II IGF Receptor** (also known as the Mannose-6-phosphate receptor):
    *   Structurally distinct from the insulin receptor and lacks intrinsic Tyrosine Kinase activity.
    *   Binds primarily **IGF-II**.
    *   Acts as a "clearance receptor" to limit IGF-II signaling through the Type I IGF Receptor.

### Physiological Actions
*   **Cellular Growth:** Stimulates Cellular proliferation and Cellular differentiation across diverse tissues.
*   **Metabolism:** Increases Glucose uptake and Amino acid uptake into cells.
*   **Synthesis:** Promotes robust Protein synthesis and [[DNA Replication|DNA synthesis]].
*   **Skeletal Growth:** Acts on the Epiphyseal growth plate to stimulate Chondrocyte proliferation and linear bone growth. (Note: Growth Hormone also has some direct effects on the growth plate independent of IGF-I).

### Comparison Table: Insulin vs. IGF-I vs. IGF-II

| Feature | Insulin | IGF-I | IGF-II |
| :--- | :--- | :--- | :--- |
| **Other Names** | None | Somatomedin C | Multiplication-stimulating activity (MSA) |
| **Number of Amino Acids** | 51 | 70 | 67 |
| **Primary Source** | Pancreatic [[Beta cells]] | Liver and diverse extrahepatic tissues | Diverse tissues |
| **Primary Regulator** | Blood Glucose | Growth Hormone (after birth), Nutritional status | Unknown |
| **Plasma Levels** | 0.3-2 ng/mL | 10-700 ng/mL (Peaks at puberty) | 300-800 ng/mL |
| **Plasma Binding Proteins** | No | Yes | Yes |
| **Major Physiologic Role** | Control of metabolism | Postnatal growth (Skeletal and cartilage) | Fetal and placental growth |

### Diagnostic Application
*   Measuring plasma **IGF-I** is a highly reliable clinical indicator for evaluating Growth Hormone disorders. Low levels of IGF-I assist in diagnosing **[[Pituitary Dwarfism]]** (GH deficiency), while high levels indicate **[[Gigantism]]** (in children) or **[[Acromegaly]]** (in adults).

*Mnemonic for recalling the timeline of IGF actions:*
*   **IGF-1** is for **1**ndividuals growing up (Postnatal and Puberty growth - regulated by GH).
*   **IGF-2** is for **2** cells multiplying in the womb (Fetal growth - independent of GH).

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
