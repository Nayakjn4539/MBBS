---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 304
---

# Pyruvate

### Pyruvate in Metabolic Pathways of Glucose

Pyruvate is a critical 3-carbon keto acid that serves as the terminal product of aerobic [[glycolysis]] and acts as a central metabolic junction point linking [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]], [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]], and amino acid metabolism. One molecule of [[glucose]] undergoes glycolysis to yield two molecules of pyruvate in the [[cytoplasm]]. 

> [!warning] Diagram Alert
> Flowchart demonstrating the central role of Pyruvate as a junction point, showing arrows diverging to Acetyl-CoA, Lactate, Oxaloacetate, and Alanine

---

### Fates of Pyruvate (The Junction Point)

Because pyruvate occupies a pivotal metabolic junction, its fate is determined by the oxygen availability and the energy state of the cell. 

#### 1. Conversion to Acetyl-CoA (Oxidative Decarboxylation)
*   **Enzyme:** [[Pyruvate Dehydrogenase Complex]] (PDH).
*   **Location:** Mitochondrial matrix.
*   **Significance:** This is a strictly irreversible reaction representing the committed step of complete glucose oxidation. The resulting Acetyl-CoA enters the [[Citric Acid Cycle\|TCA cycle]] for [[Adenosine Triphosphate|ATP]] generation or is used for [[Lipogenesis\|fatty acid synthesis]].
*   **Irreversibility:** Because the PDH reaction is irreversible, there is no net synthesis of glucose from fat in humans.
*   **Cofactors Required:** The PDH complex requires 5 cofactors.
    *   *Mnemonic to remember PDH Cofactors:* **"Tender Loving Care For Nancy"**
    *   **T** = Thiamine pyrophosphate (TPP, Vitamin B1)
    *   **L** = Lipoic acid (Lipoamide)
    *   **C** = Coenzyme A (CoA, Vitamin B5)
    *   **F** = FAD (Vitamin B2)
    *   **N** = NAD+ (Vitamin B3)

#### 2. Conversion to Lactate (Reduction)
*   **Enzyme:** [[Lactate Dehydrogenase]] (LDH).
*   **Location:** Cytoplasm.
*   **Significance:** This is the primary fate of pyruvate under anaerobic conditions (e.g., actively contracting skeletal muscle) and in cells lacking [[mitochondria]] (e.g., mature [[Red Cells|erythrocytes]]).
*   **Mechanism:** Reduces pyruvate to lactate while oxidizing [[NADH]] back to NAD+. This regeneration of NAD+ is absolutely essential to keep glycolysis running.
*   **[[Cori Cycle]]:** Lactate produced in muscles and red blood cells is transported via the blood to the liver, where it is reconverted back into glucose through [[gluconeogenesis]].

#### 3. Conversion to [[Oxaloacetate]] (Carboxylation)
*   **Enzyme:** Pyruvate Carboxylase.
*   **Location:** Mitochondria.
*   **Significance:** This is a major anaplerotic reaction (replenishes TCA cycle intermediates) and serves as the very first step in gluconeogenesis.
*   **Requirements:** Requires ATP, [[Carbon Dioxide Transport in Blood\|Carbon dioxide]] ($CO_2$), and the coenzyme [[Vitamin B7|Biotin]] (Vitamin B7). 
*   **Regulation:** Strongly activated allosterically by Acetyl-CoA. When ATP and Acetyl-CoA are high, pyruvate is shunted away from the TCA cycle and toward glucose synthesis.

#### 4. Conversion to [[Alanine]] (Transamination)
*   **Enzyme:** [[Alanine transaminase|Alanine Aminotransferase]] (ALT) / Glutamate-Pyruvate Transaminase (GPT).
*   **Significance:** Plays a crucial role in the [[Glucose-Alanine Cycle]] (Cahill cycle). 
*   **Mechanism:** In skeletal muscle during starvation, amino groups from protein breakdown are transferred to pyruvate to form alanine. Alanine travels to the liver, where it drops off its amino group (for the [[Urea cycle]]) and its carbon skeleton (reconverted to pyruvate) is used for gluconeogenesis.

#### 5. Conversion to Malate
*   **Enzyme:** Malic enzyme (NADP+-dependent malate dehydrogenase).
*   **Significance:** Converts pyruvate to malate with the concomitant generation of [[NADPH]], which is primarily utilized for fatty acid synthesis.

---

### Summary Table: Fates of Pyruvate

| Fate / End Product | Enzyme Involved | Biological Significance | Metabolic Condition |
| :--- | :--- | :--- | :--- |
| **Acetyl-CoA** | Pyruvate Dehydrogenase Complex | Entry into TCA Cycle or [[Lipogenesis]] | Aerobic (Well-fed state) |
| **Lactate** | Lactate Dehydrogenase | Sustains glycolysis by regenerating NAD+; Cori cycle | Anaerobic, Hypoxia, RBCs |
| **Oxaloacetate** | Pyruvate Carboxylase | Gluconeogenesis & TCA cycle replenishment | Fasting, High Acetyl-CoA |
| **Alanine** | Alanine Aminotransferase | Safe nitrogen transport via Glucose-Alanine Cycle | Starvation/Fasting |

---

### Clinical Significance & Pathologies

#### 1. Pyruvate Dehydrogenase Deficiency
*   An [[Inborn errors of metabolism|inborn error of metabolism]] restricting the conversion of pyruvate to Acetyl-CoA.
*   **Pathogenesis:** Pyruvate accumulates and is shunted into alternate pathways, predominantly generating excess lactate (via LDH) and alanine (via ALT).
*   **Clinical Features:** Manifests with severe [[Metabolic Acidosis|lactic acidosis]], developmental delay, severe neurological disturbances, and [[Hypoglycemia in neonate|hypoglycemia]].
*   **Treatment:** Ketogenic diet (high fat, low carbohydrate) to bypass the PDH step by directly providing Acetyl-CoA through [[Hepatic Fatty Acid Oxidation|fatty acid oxidation]]. 

#### 2. Pyruvate Carboxylase Deficiency
*   A rare metabolic defect inhibiting the first step of gluconeogenesis.
*   **Clinical Features:** Patients present with profound hypoglycemia (due to inability to synthesize glucose), moderate-to-severe lactic acidosis, and mental retardation. 

#### 3. [[Warburg Effect]] in Cancer Metabolism
*   Normal cells metabolize pyruvate via oxidative pathways when oxygen is available. 
*   **Pathogenesis in Cancer:** [[Clinical Aspects of Neoplasia|Cancer cells]] have high rates of glucose uptake and preferentially convert pyruvate to lactate even when adequate oxygen is availableâ€”a phenomenon termed aerobic glycolysis. 
*   This metabolic reprogramming provides the tumor cells with rapid ATP and metabolic intermediates needed for robust cell division and biomass building. This principle is exploited clinically in Fluorodeoxyglucose Positron Emission Tomography (FDG-PET) scanning to locate rapidly growing tumors.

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
