---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 415
---

# Red Cells

### General Characteristics and Dimensions
The normal human red blood cell (or [[Hemoglobin|erythrocyte]]) is a circular, non-nucleated, and biconcave disc.
*   **Diameter:** 7.5 Âµm (ranges from 7 to 8 Âµm).
*   **Thickness:** 2 Âµm at the thickest peripheral edge and 1 Âµm at the center.
*   **Surface Area:** 140 ÂµmÂ².
*   **Lifespan:** Approximately 120 days, after which senescent cells are removed and destroyed by the [[mononuclear phagocyte system]] (primarily [[macrophages]] in the [[spleen]]).

> [!warning] Diagram Alert
> Biconcave structure of a normal red blood cell showing dimensions and central pallor

### Normal Red Cell Count
The concentration of [[Red Cells|erythrocytes]] varies significantly with age and gender:
*   **Adult Males:** 4.5-6.0 million/mmÂ³ (average 5.2 million).
*   **Adult Females:** 4.0-5.5 million/mmÂ³ (average 4.7 million).
*   **Newborns:** 6.0-8.0 million/mmÂ³ (due to early hemoconcentration, which rapidly decreases over the first 2-4 months).
*   **Children:** 3.0-5.0 million/mmÂ³.

### Composition
Erythrocytes are highly specialized cells lacking major organelles to maximize the storage of oxygen-carrying proteins. 

| Component | Percentage | Key Constituents |
| :--- | :--- | :--- |
| **Water** | 62.5% | Intracellular hydration medium |
| **Hemoglobin** | 35% | Accounts for roughly 90% of the dry weight of the cell, giving the red cell its characteristic color |
| **Other Substances** | 2.5% | [[Glucose]], lipids (such as cephalin, [[cholesterol]], lecithin), proteins (e.g., [[glutathione]]), and vital enzymes (e.g., carbonic anhydrase, [[catalase]], glycolytic enzymes) |

### Structure and Membrane Properties
*   **Biconcave Shape:** This configuration provides a much greater surface area-to-volume ratio compared to a spherical cell of the same size, maximizing the efficiency of gas exchange.
*   **Membrane Deformability:** The red cell membrane is highly deformable and plastic. This allows the cells to squeeze through narrow capillaries and the tiny physical constraints of the splenic pulp without rupturing.
*   **Cytoskeleton:** The structural integrity and deformability are maintained by a specialized membrane skeleton composed of structural proteins, most notably ankyrin and spectrin.
*   **Osmotic Resistance:** The unique biconcave configuration allows the cell to swell significantly before the membrane stretches and ruptures, enabling the red cell to resist osmotic lysis.

*Mnemonic to remember key structural proteins of the RBC membrane:*
**"RBCs are Super Agile"**
**S** = **S**pectrin
**A** = **A**nkyrin

### Functions of Red Blood Cells
1. **Gas Transport:** The primary function is the transport of oxygen from the lungs to the tissues, and carbon dioxide from the tissues back to the lungs.
2. **Acid-Base Buffering:** Hemoglobin within the RBCs acts as one of the most important intracellular blood buffers to maintain systemic acid-base homeostasis.

### Abnormal Red Blood Cell Forms (Pathological Variations)
Alterations in the shape or size of erythrocytes are highly diagnostic for specific hematological diseases.

| Abnormal Cell Type | Morphological Description | Associated Clinical Conditions |
| :--- | :--- | :--- |
| **Microcyte** | Abnormally small red blood cell | [[Iron deficiency anemia]], [[Thalassemia]] |
| **Macrocyte** | Abnormally large red blood cell | [[Megaloblastic anemia]] (e.g., [[Vitamin B12 deficiency]] or folic acid deficiency) |
| **Spherocyte** | Spherical shape, lacking the typical biconcave central pallor | [[Hereditary spherocytosis]], autoimmune hemolytic anemia |
| **Acanthocyte** | Irregularly shaped cell with 2-10 spicules of variable length | [[Abetalipoproteinemia]], alcoholic liver disease, malabsorptive states |
| **Drepanocyte** | Sickle-shaped red cell | [[Sickle cell anemia]] |
| **Echinocyte** | Burr cell or crenated red cell with uniform, short projections | [[Uremia]], severe liver disease |
| **Target Cell** | Deeply stained central round area surrounded by a clear ring (bullseye) | Chronic liver disease, Thalassemia |
| **Schistocyte** | Fragmented red blood cell pieces | Microangiopathic hemolytic anemias |

### Red Cell Indices
Quantitative measurements known as [[blood indices]] are crucial for the classification and diagnosis of various types of [[Definition and Classification of Anemia|anemia]]:
*   **Mean Corpuscular Volume (MCV):** Normal is ~87 fL. Indicates the average size of the RBCs.
*   **Mean Corpuscular Hemoglobin (MCH):** Normal is ~29 pg. Indicates the average amount of hemoglobin per cell.
*   **Mean Corpuscular Hemoglobin Concentration (MCHC):** Normal is ~34 g/dL. Indicates the concentration of hemoglobin in a given volume of packed RBCs.
*   **Mean Cell Diameter (MCD):** 7.5 Âµm.

### Rouleaux Formation and ESR
Under normal conditions, RBCs possess negative surface charges that repel each other, keeping them equally suspended in the plasma. In certain pathological states (e.g., infection, inflammation, malignancy, or collagen diseases), abnormal or inflammatory proteins neutralize these negative charges, causing RBCs to stick together and stack like coins, a process known as Rouleaux formation. This physical phenomenon is the physiological basis for an increased ESR (ESR), serving as an important clinical marker for disease intensity.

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
