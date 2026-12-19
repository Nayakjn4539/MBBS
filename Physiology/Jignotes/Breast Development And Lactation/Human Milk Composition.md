---
status: pending
tags: []
subject: Physiology
topic: Breast Development And Lactation
up: 1081
---

# Human Milk Composition

### Overview of Milk Production Phases

The composition of [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]] changes dynamically to meet the nutritional and immunological needs of the developing newborn. 

*   **[[Colostrum]] (Days 1-5):** The initial watery fluid secreted during late pregnancy and the first few days postpartum. It is characterized by high concentrations of [[Protein|protein]], [[immunoglobulins]] (especially secretory IgA), and lactoferrin, but possesses lower concentrations of [[carbohydrates]] and fat compared to mature milk.
*   **Transitional Milk (Days 6-14):** Represents the shift from colostrum to mature milk. Occurs after the sudden postpartum drop in [[estrogen]] and [[progesterone]], which removes the inhibition on [[prolactin]] and initiates copious milk secretion (Lactogenesis II).
*   **Mature Human Milk (After 2 weeks):** A highly stable, nutritionally balanced emulsion of fat, [[lactose]], and protein. It contains approximately 88.5% water and 11.5% total solids.

> [!warning] Diagram Alert
> Pie chart showing the percentage composition of water, lactose, fat, and protein in mature human milk

### Major Constituents of Mature Human Milk

**1. Carbohydrates (6.5% - 8.5%)**
*   **Lactose** is the primary carbohydrate (milk sugar). 
*   Human milk contains roughly 50% more lactose than cow's milk. 
*   **Functions:** Provides an easily accessible energy source, facilitates calcium absorption, and supports the colonization of beneficial Lactobacillus bifidus in the infant gut.

**2. Proteins (1.0% - 2.0%)**
*   Total protein content is lower in human milk compared to cow's milk, preventing excessive renal solute load in the infant.
*   **Casein to Lactalbumin ratio:** In human milk, the ratio is **1:2** (whey-dominant), making it highly digestible and easily assimilated. In contrast, cow's milk has a ratio of **3:1** (casein-dominant), which forms tough, hard-to-digest curds in the infant stomach.
*   The low gastric acidity of the newborn prevents denaturation of important functional proteins, while high intestinal permeability allows intact absorption of immunoglobulins.

**3. [[Fats]] (3.0% - 5.0%)**
*   Provides the major fraction of caloric energy.
*   Highly rich in essential [[Lipid Chemistry|polyunsaturated fatty acids]]. 
*   **Linoleic acid** constitutes about 8.3% of the fat in human milk (compared to only 1.6% in cow's milk), which is critical for neonatal brain and retinal development.

**4. Minerals and Electrolytes (Ash)**
*   Human milk contains roughly one-third the mineral ash of cow's milk, safeguarding the immature neonatal kidneys from osmotic overload.
*   **Key Electrolytes:** [[Sodium]] (15 mg/dL), [[Potassium]] (55 mg/dL), Chloride (43 mg/dL), [[Calcium]] (33 mg/dL), and [[Phosphorus]] (15 mg/dL).

### Bioactive and Immunological Factors

Human milk is a living fluid that confers significant passive immunity and developmental advantages to the infant:
*   **Immunoglobulins:** Predominantly Secretory IgA, which coats the infant's gastrointestinal tract and prevents pathogen adherence.
*   **Lactoferrin:** An iron-binding protein that inhibits the growth of iron-dependent bacteria (e.g., *E. coli*) and promotes iron absorption in the infant.
*   **Lysozyme:** An enzyme that directly lyses bacterial cell walls.
*   **[[Macrophages]] and [[Lymphocytes]]:** Actively phagocytose pathogens.
*   **Growth Factors:** Contains Epidermal Growth Factor (EGF), Insulin-like Growth Factor I (IGF-I), and [[Insulin]], which promote the maturation of the neonatal intestinal mucosa.

> **Mnemonic for the major components of Breast Milk:**
> ***W*hy *L*ittle *F*ants *P*refer *M*om's *V*olume?**
> *   **W**ater (88.5%)
> *   **L**actose (6.5 - 8.5%)
> *   **F**at (3 - 5%)
> *   **P**rotein (1 - 2%)
> *   **M**inerals (Ash)
> *   **V**itamins

### Comparison of Human Colostrum, Mature Human Milk, and Cow's Milk

| Component (per 100 mL/g) | Human Colostrum | Mature Human Milk | Cow's Milk |
| :--- | :--- | :--- | :--- |
| **Water (g)** | 88.0 | 88.5 | 87.0 |
| **Protein (g)** | 2.7 | 1.2 | 3.3 |
| **Casein:Lactalbumin Ratio** | - | 1:2 | 3:1 |
| **Lactose (g)** | 5.3 | 6.8 | 5.0 |
| **Fat (g)** | 2.9 | 3.8 | 3.7 |
| **Linoleic acid (% of fat)** | - | 8.3% | 1.6% |
| **Calcium (mg)** | 31 | 33 | 125 |
| **Phosphorus (mg)** | 14 | 15 | 100 |
| **Sodium (mg)** | 92 | 15 | 58 |
| **Energy (kcal)** | ~58 | ~67 | ~65 |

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
