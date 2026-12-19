---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 108
---

# Iso-enzymes

### Definition and General Concept
[[Enzyme\|Isoenzymes]] (or isozymes) are physically distinct molecular forms of the same [[Enzyme|enzyme]] that catalyze the identical [[Lecithin-cholesterol acyltransferase#Biochemical Reaction|biochemical reaction]] but exhibit different physical, chemical, and kinetic properties. 

*   **True Isoenzymes:** These are products of different [[Gene|genes]] (e.g., salivary amylase and [[pancreatic amylase]]).
*   **Other Causes of Isomerism:** They can also arise from different combinations of multiple polypeptide subunits (oligomers) or due to [[Translation#Post-translational Modifications|post-translational modifications]] (e.g., varying [[Carbohydrates|carbohydrate]] content like sialic acid residues).

### Differentiating Characteristics of Isoenzymes
While isoenzymes catalyze the exact same reaction, they can be differentiated and separated in the laboratory based on the following properties:
1.  **Electrophoretic mobility:** Differences in net charge allow separation via[[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]]].
2.  **Kinetic properties:** Different affinity for the substrate, reflected by different Km values and Vmax.
3.  **Susceptibility to inhibitors:** Variation in response to specific chemical inhibitors.
4.  **Heat stability:** Variation in resistance to thermal denaturation (e.g., heat-stable vs. heat-labile forms).
5.  **Tissue localization:** Different forms predominate in specific organs or tissues.
6.  **Co-factor requirements:** Some may require different coenzymes (e.g., NAD+ vs. NADP+).
7.  **Immunological properties:** They react differently to specific [[monoclonal antibodies]].

> [!warning] Diagram Alert
> Electrophoretic migration pattern showing the distinct bands of different isoenzymes like LDH 1-5 or CK 1-3 migrating from the cathode to the anode

---

### Clinically Important Isoenzymes

#### 1. [[Lactate Dehydrogenase]] (LDH)
Lactate dehydrogenase is a tetrameric enzyme consisting of four subunits. There are two distinct monomer types: **H (Heart)** and **M (Muscle)**. Their various combinations yield five distinct isoenzymes.

| Isoenzyme | Subunit Composition | Electrophoretic Mobility | Predominant Tissue Localization | Clinical Elevation |
| :--- | :--- | :--- | :--- | :--- |
| **[[Lactate dehydrogenase\|LDH-1]]** | H4 | Fastest (moves closest to anode) | Heart muscle, [[Red Cells\|Erythrocytes]] | Myocardial infarction, [[Auto-immune hemolytic anemia\|Hemolytic anemia]] |
| **LDH-2** | H3M1 | Faster | Erythrocytes, Heart muscle | [[Megaloblastic anemia]] |
| **LDH-3** | H2M2 | Intermediate | Brain, [[Kidney]], [[Lung]] | [[Pulmonary Embolism   (Concept chapter Lung)\|Pulmonary embolism]] |
| **LDH-4** | H1M3 | Slower | Liver, [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]] | Hepatic injury |
| **LDH-5** | M4 | Slowest (closest to cathode)| Skeletal muscle, Liver | Hepatitis, Skeletal muscle disease |

*   **Clinical Pearl - The "Flipped Pattern":** Normally, the concentration of LDH-2 is greater than LDH-1 in the serum. In an acute myocardial infarction, the damaged cardiomyocytes release massive amounts of LDH-1, causing the LDH-1 levels to exceed LDH-2. This reversal of the normal ratio is known as the **flipped pattern** of LDH.

> **Mnemonic:** To remember extreme LDH locations: **"1 Heart, 5 Muscles"** (LDH-1 is in the Heart, LDH-5 is in Skeletal Muscle/Liver).

#### 2. [[Creatine Kinase]] (CK / CPK)
Creatine kinase is a dimeric enzyme composed of two subunits: **B (Brain)** and **M (Muscle)**. These combine to form three isoenzymes.

| Isoenzyme | Subunit Composition | Tissue Localization | Clinical Significance |
| :--- | :--- | :--- | :--- |
| **CK-1 (CK-BB)** | BB | Brain, [[Geriatric Health Problems\|Prostate]], Gut | Elevated in CNS diseases, Brain tumors |
| **CK-2 (CK-MB)** | MB | Heart muscle (accounts for ~20% of cardiac CK) | Highly specific early marker for Myocardial infarction |
| **CK-3 (CK-MM)** | MM | Skeletal muscle and Heart muscle | Elevated in [[Muscular dystrophy]], Crush injuries |

*   **Electrophoretic mobility:** CK-1 is the fastest moving, while CK-3 is the slowest.
*   **Clinical Pearl:** CK-MB begins to rise within 4-6 hours after a myocardial infarction, making it a crucial early cardiac biomarker.

#### 3. [[Alkaline Phosphatase]] (ALP)
Alkaline phosphatase functions as a monomer, but exists in at least six multiple forms. The differences are largely due to varying carbohydrate content (specifically sialic acid residues).
*   **alpha1-ALP:** Moves with alpha1-globulins.
*   **alpha2-heat labile ALP:** Elevated in hepatitis and biliary obstruction.
*   **alpha2-heat stable ALP:** Present in normal serum.
*   **pre-beta ALP:** Elevated in bone diseases (e.g., [[Rickets]], [[Paget's Disease of Bone|Paget's disease]]).
*   **Regan isoenzyme:** A placental isoenzyme that is heat-stable. It is clinically significant because it is ectopically produced by certain [[Xeroderma Pigmentosum#Malignancies|malignancies]] (e.g., lung cancer, [[breast cancer]]) and serves as a tumor marker.

#### 4. [[Acid Phosphatase]] (ACP)
Used historically to diagnose prostate cancer. 
*   **Tartrate-labile ACP:** Specific to the [[prostate gland]]. 
*   **Tartrate-stable ACP:** Found in erythrocytes and [[macrophages]]. 
*   *Note:* The inhibition of prostate ACP by tartrate allows for the differentiation of the prostate isoenzyme from other tissue sources.

#### 5. [[Hexokinase]] vs. [[Glycolysis|Glucokinase]]
These are classic examples of isoenzymes differing drastically in their kinetic properties:
*   **Hexokinase:** Found in most tissues, has a very low Km value (high affinity for [[glucose]]), and is inhibited by its product, glucose-6-phosphate.
*   **Glucokinase (Hexokinase IV):** Found exclusively in the liver and pancreatic beta cells, has a high Km value (low affinity), is *not* inhibited by glucose-6-phosphate, and is induced by [[insulin]]. It acts as a glucose sensor to regulate [[Blood glucose homeostasis|blood glucose]] after meals.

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
