---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 493
---

# Anemia of Folate Deficiency

### Definition and Pathophysiology
Anemia of folate deficiency is a type of [[megaloblastic anemia]] resulting from inadequate levels of [[Folic Acid|folic acid]] (pteroylmonoglutamic acid). 

*   **Biochemical Role:** [[Folate]] acts as a vital 1-carbon unit carrier via its active derivative, tetrahydrofolic acid (FH4). 
*   **Key Metabolic Reactions:** FH4 serves as the biologic "middleman" to donate one-carbon fragments essential for:
    1.  **Purine synthesis**
    2.  **dTMP synthesis**: Conversion of deoxyuridine monophosphate (dUMP) to deoxythymidine monophosphate (dTMP).
    3.  **Methionine synthesis**: Conversion of [[One-Carbon Metabolism|homocysteine]] to [[methionine]] (a reaction that also requires [[Vitamin B12\|vitamin B12]]).
*   **Mechanism of Anemia:** The inability to synthesize dTMP halts [[DNA Replication|DNA synthesis]] in rapidly dividing cells. This leads to a maturation arrest of the nucleus while cytoplasmic maturation (RNA and protein synthesis) continues, resulting in characteristic nuclear-cytoplasmic asynchrony and the production of abnormally large red cell precursors (megaloblasts). 

> [!warning] Diagram Alert
> Flowchart demonstrating the role of tetrahydrofolate in purine and pyrimidine synthesis and the metabolic block caused by folate deficiency

### Dietary Sources and Absorption
*   **Rich sources:** Green leafy vegetables, meat, and legumes.
*   **Poor sources:** Milk is a poor source. 
*   **Preparation loss:** Boiling of food easily destroys folate.
*   **Absorption:** Ingested as polyglutamates, broken down into monoglutamates in the intestines, and absorbed primarily in the upper small intestine.

### Etiology (Causes of Deficiency)
Causes of folate deficiency can be easily remembered using the mnemonic **A PIMAD**:

*   **A**lcoholism: Chronic alcoholism induces rapid degeneration of [[Vitamin B6|pyridoxine]] and interferes with folate metabolism and absorption.
*   **P**regnancy and Infancy: Increased physiological demand for DNA synthesis.
*   **I**ntestinal Malabsorption: [[Celiac disease]], tropical sprue, and partial gastrectomy impair absorption.
*   **M**alignancy and Marrow overactivity: Disseminated cancer and chronic hemolytic anemias drastically increase folate requirement. 
*   **A**ntifolate Drugs: Use of metabolic inhibitors of DNA synthesis ([[Methotrexate]], [[Trimethoprim]]) or anticonvulsants ([[Phenytoin]]).
*   **D**ialysis: Excess loss of water-soluble folate during hemodialysis.

### Clinical Features
*   **Anemia Symptoms:** Insidious onset of weakness, fatigue, breathlessness, and pallor.
*   **Gastrointestinal:** Weight loss, glossitis (smooth, painful, beefy red tongue), and angular cheilosis.
*   *Crucial Distinction:* **No neurological manifestations** are present. Folate deficiency does *not* cause [[Vitamin B12 Deficiency#Subacute Combined Degeneration of the Spinal Cord|subacute combined degeneration of the spinal cord]], which is uniquely seen in [[vitamin B12 deficiency]].

### Laboratory Diagnosis

**1. Peripheral Blood Smear**
*   **Red Blood Cells (RBCs):** Macrocytosis with characteristic macro-ovalocytes (enlarged, egg-shaped red cells lacking central pallor). Marked anisocytosis and poikilocytosis are present.
*   **White Blood Cells (WBCs):** Hypersegmented neutrophils (having 5 or more nuclear lobes) are a hallmark finding.
*   **Other:** Pancytopenia may be seen in severe cases. Reticulocyte count is inappropriately low due to ineffective erythropoiesis.

**2. Bone Marrow Examination**
*   **Cellularity:** Markedly hypercellular marrow.
*   **Erythropoiesis:** Presence of abnormally large erythroid precursors called megaloblasts exhibiting nuclear-cytoplasmic asynchrony (large nuclei with open, sieve-like chromatin despite a well-hemoglobinized cytoplasm).
*   **Myelopoiesis:** Giant metamyelocytes and stab forms are visible.

**3. Biochemical Tests**
*   **Serum folate:** Decreased (typically < 6 ng/mL).
*   **Serum homocysteine:** Elevated (due to failed conversion to methionine).
*   **Methylmalonic acid (MMA):** **Normal**. This is the most sensitive test to differentiate from B12 deficiency.
*   **[[FIGLU excretion test]] (Histidine loading test):** Increased urinary excretion of formiminoglutamic acid (FIGLU). The metabolism of [[histidine]] requires THF to form [[glutamic acid]]; without it, FIGLU accumulates.

### Differentiating Folate vs. Vitamin B12 Deficiency

| Feature/Investigation | Folate Deficiency | Vitamin B12 Deficiency |
| :--- | :--- | :--- |
| **Neurological manifestations** | Absent | Present |
| **Serum folate** | Decreased | Normal or Increased |
| **Serum Vitamin B12** | Normal | Decreased |
| **Serum homocysteine** | Elevated | Elevated |
| **Methylmalonic acid (MMA)** | **Normal** | **Elevated** |
| **Urinary FIGLU** | Markedly Elevated | Normal or slightly elevated |

### Treatment and Clinical Precaution
*   **Therapy:** Administration of oral folic acid supplementation. Response is monitored via the appearance of reticulocytosis in the peripheral blood.
*   **Major Clinical Warning:** It is absolutely essential to exclude vitamin B12 deficiency before initiating folate therapy. Giving folate alone to a B12-deficient patient will correct the megaloblastic anemia (masking the hematological signs) but will fail to prevent, and may significantly worsen, the irreversible neurological deficits.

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
