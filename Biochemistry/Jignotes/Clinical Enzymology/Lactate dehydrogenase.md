---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 134
---
# Lactate dehydrogenase

### Overview of Lactate Dehydrogenase (LDH)

Lactate Dehydrogenase (LDH) is an intracellular enzyme belonging to the oxidoreductase class of enzymes. It is widely distributed across all cells in the human body, with particularly high concentrations in the myocardium, liver, skeletal muscle, kidneys, and [[Red Cells|erythrocytes]]. 

*   **Catalytic Function:** LDH catalyzes the reversible interconversion of [[pyruvate]] and lactate using NAD+ and [[NADH]] as a coenzyme pair. This is a critical step in [[anaerobic glycolysis]], allowing the regeneration of NAD+ to sustain continued glycolysis in environments depleted of oxygen (or in cells lacking mitochondria, such as erythrocytes).
*   **Molecular Structure:** It is a tetrameric protein made of four polypeptide subunits. Each subunit has a molecular weight of approximately 32 kD.

### Isoenzymes of LDH

There are two primary types of polypeptide chains that make up the active tetramer:
1.  **H chain** (Heart type)
2.  **M chain** (Muscle type)

The random combination of these two subunits into tetramers yields five distinct [[Enzyme|isoenzymes]], which can be separated based on their net charge using cellulose acetate electrophoresis at pH 8.6. 

> [!warning] Diagram Alert
> Electrophoretic separation of LDH isoenzymes showing normal distribution versus the flipped pattern in Myocardial Infarction and elevation of LDH5 in liver disease

**Mnemonic to remember mobility:** 
*   **H** stands for **H**eart and **H**igh speed (LDH-1 moves the fastest towards the anode).
*   **M** stands for **M**uscle and **M**otionless (LDH-5 is the slowest, staying near the cathode).

#### Table: Characteristics and Clinical Significance of LDH Isoenzymes

| Isoenzyme | Subunit Composition | Electrophoretic Mobility | Principal Tissue Source | Diagnostic Importance (Elevated Levels) |
| :--- | :--- | :--- | :--- | :--- |
| **LDH-1** | H4 | Fastest (Anodal) | Myocardium, Erythrocytes | Myocardial infarction, [[Megaloblastic anemia]], [[Auto-immune hemolytic anemia\|Hemolytic anemia]] |
| **LDH-2** | H3M1 | Faster | Myocardium, Erythrocytes | Same as LDH-1 (Normally highest fraction in serum) |
| **LDH-3** | H2M2 | Intermediate | Brain, Kidneys, Lungs, [[White Blood Cells\|Leukocytes]], [[Spleen]] | [[Leukemia]], Malignancy, Pulmonary infarction |
| **LDH-4** | H1M3 | Slow | Liver, Skeletal muscle | Hepatic or muscle damage |
| **LDH-5** | M4 | Slowest (Cathodal) | Skeletal muscle, Liver | Acute hepatitis, [[Muscular dystrophy]], Toxic liver cell necrosis |

*Note on Atypical Isoenzymes:* 
*   **LDHx** (or **LDHc**): A sixth atypical LDH found specifically in post-pubertal testis and spermatozoa. 
*   **LDH6**: Sometimes found in the sera of severely ill patients or those with impending death.

### Clinical Significance of LDH

Because LDH is a widely distributed non-functional plasma enzyme, its elevation in serum indicates cellular necrosis and leakage into the bloodstream. Normal serum total LDH levels range from 50 to 200 IU/L (or up to 250 IU/L depending on the reference lab). 

#### 1. Myocardial Infarction (MI) and the "Flipped Pattern"
*   **Normal Serum Ratio:** In a healthy individual, the concentration of LDH-2 is greater than LDH-1. 
*   **Pathological Shift:** During an acute myocardial infarction, the damaged myocardium releases massive amounts of LDH-1 into the blood. Within 12 to 24 hours post-infarction, the level of LDH-1 surpasses that of LDH-2. This reversal of the normal ratio (LDH-1 > LDH-2) is clinically termed the **flipped pattern of LDH**.
*   **Diagnostic Utility:** LDH rises later than [[Creatine Kinase]] (CK-MB) and [[Aspartate Transaminase]] (AST). It peaks around 48 to 72 hours and remains elevated for 10 to 14 days. Due to this prolonged elevation, LDH is extremely valuable for the *late diagnosis* of a myocardial infarction.

#### 2. Hepatic Diseases
*   Elevation of total LDH and specifically **LDH-5** is an indicator of [[Chronic Liver Disease|liver disease]]. 
*   Marked increases are seen in infective hepatitis, toxic hepatitis, and cirrhosis.

#### 3. Hematological Disorders
*   **Megaloblastic anemia** and **[[Pernicious anemia]]**: Extremely high levels of LDH (specifically LDH-1 and LDH-2) are observedâ€”often reaching up to 50 times the upper normal limit. This is due to the destruction of erythrocyte precursors in the bone marrow (ineffective erythropoiesis).
*   **Hemolytic anemia**: Intravascular or extravascular hemolysis leads to the release of RBC-derived LDH into the plasma.

#### 4. Malignancies and Body Fluids
*   Serum LDH levels frequently rise in widespread [[Xeroderma Pigmentosum#Malignancies|malignancies]], advanced leukemias, and [[Lymphoma|lymphomas]] (often seeing elevations in LDH-2, LDH-3, and LDH-4).
*   **Fluid Analysis:** Analyzing LDH levels in body cavity fluids (e.g., [[cerebrospinal fluid]], [[pleural fluid]], ascitic fluid) helps differentiate between transudates and exudates. Elevated LDH in these fluids often indicates the presence of a malignant tumor or infectious exudate (such as tuberculous pleural effusion or meningitis).

#### 5. Muscle Diseases
*   Significant elevations of **LDH-5** are noted in skeletal muscle trauma, crush injuries, and muscular dystrophy.

### Pre-analytical Precautions

*   **Hemolysis Warning:** Erythrocytes contain roughly 80 to 100 times more LDH activity than normal serum. Therefore, it is critical that blood samples drawn for LDH assay remain completely unhemolyzed. Even slight in vitro hemolysis will release RBC LDH into the serum, leading to a false-positive result. 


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
