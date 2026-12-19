---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 714
---

# Lactic Acid Formation

**Lactic acid formation** is a critical metabolic process that occurs during **carbohydrate metabolism**, specifically under anaerobic conditions or in cells lacking mitochondria. It provides a rapid, albeit inefficient, mechanism to generate **[[Adenosine Triphosphate|ATP]]** to meet the body's energy demands when oxidative phosphorylation is compromised or insufficient.

#### Biochemical Pathway: Anaerobic Glycolysis
During **[[glycolysis]]** (the Embden-Meyerhof pathway), a molecule of **[[glucose]]** is broken down into two molecules of **pyruvic acid** (or **[[pyruvate]]**). The fate of pyruvate depends heavily on oxygen availability:
*   **Aerobic Conditions:** Pyruvate enters the **[[mitochondria]]** and is converted into **[[Acetyl-CoA carboxylase|acetyl-CoA]]**, proceeding into the **[[citric acid cycle]]** for complete oxidation.
*   **Anaerobic Conditions:** When oxygen is scarce (e.g., during strenuous exercise) or in cells lacking mitochondria (e.g., **[[Red Cells|erythrocytes]]**), pyruvate is reduced to **[[Lactic Acid Formation\|lactic acid]]** (or **lactate**) in the cytoplasm.

> [!warning] Diagram Alert
> Flowchart demonstrating the breakdown of Glucose to Pyruvate via Glycolysis, and the subsequent conversion of Pyruvate to Lactic Acid under anaerobic conditions, highlighting the regeneration of NAD+

#### Role of Skeletal Muscle in Lactic Acid Production
**[[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]]** is a major site of **lactic acid** generation, particularly during intense physical exertion. 
*   **Enzymatic Limitation:** Muscle tissue contains **[[glycogen]]** which is broken down into **glucose-6-phosphate**. However, muscles completely lack the enzyme **glucose-6-phosphatase**. 
*   **Metabolic Consequence:** Because of this enzyme deficiency, the **glucose-6-phosphate** cannot be dephosphorylated and released into the bloodstream as free glucose. Instead, it must be catabolized down the glycolytic pathway to **pyruvate**.
*   **Lactate Diffusion:** Large amounts of this pyruvate are rapidly converted into **lactate**. The lactate then diffuses out of the **muscle fibers** and enters the systemic **circulation**.

#### Hepatic Processing and The Cori Cycle
The **lactic acid** produced by peripheral tissues must be cleared from the blood and recycled by the **liver**.
1.  **Transport:** Lactate travels via the **bloodstream** to the **liver**.
2.  **Oxidation:** Within **[[Bilirubin Metabolism|hepatocytes]]**, lactate is oxidized back into **pyruvate**.
3.  **Gluconeogenesis:** The liver utilizes this pyruvate to synthesize new **glucose** or stores it as hepatic **glycogen** via **[[gluconeogenesis]]**.

*Mnemonic to remember the Cori Cycle components:*
**C**learing **O**ut **R**eally **I**ntense **C**ramps
**C** = **C**irculation of Lactate
**O** = **O**xidation in Liver
**R** = **R**eturns as Glucose
**I** = **I**nto Muscle 
**C** = **C**ontraction resumes

#### Hormonal Influence: Epinephrine
*   **[[Epinephrine]]** and **[[norepinephrine]]** stimulate **[[glycogenolysis]]** in skeletal muscle via **[[Adenylyl Cyclase-cAMP System|cAMP]]** and **[[calcium]]** pathways.
*   This massive breakdown of muscle **glycogen** creates an abundance of **lactic acid** that spills into the blood. 
*   Once transported to the **liver**, this lactate is converted into hepatic **glycogen**. Therefore, an injection of epinephrine causes an initial drop in muscle glycogen and a subsequent *increase* in liver glycogen levels.

#### Comparison of Pyruvate Fates

| Feature | Aerobic Pathway | Anaerobic Pathway |
| :--- | :--- | :--- |
| **Oxygen Requirement** | High | None |
| **End Product** | **Acetyl-CoA**, CO2, H2O | **Lactic acid** |
| **Primary Location** | **Mitochondria** | **[[Cytoplasm]]** |
| **Energy Yield** | 38 moles of **ATP** per mole of glucose | 2 moles of **ATP** per mole of glucose |
| **Cellular Context** | Resting muscle, normal tissue perfusion | Exercising muscle, **erythrocytes**, **[[Acute Limb ischemia\|ischemia]]** |

#### Clinical and Physiological Significance
*   **[[Muscle Fatigue]]:** When a muscle is repeatedly stimulated, metabolites accumulate. The accumulation of **lactic acid**, alongside **H+ ions** and **potassium ions**, decreases intracellular pH, leading to a decline in contractile tension known as **muscle fatigue**.
*   **[[Metabolic Acidosis|Lactic Acidosis]]:** This is a severe state of **metabolic acidosis** that can occur due to prolonged **[[hypoxia]]** (e.g., in hypovolemic or cardiogenic **[[shock]]**) or in **[[Mitochondrial DNA\|mitochondrial diseases]]** where oxidative phosphorylation is defective, forcing the body to rely on anaerobic metabolism.
*   **Respiratory Compensation:** High levels of blood **lactic acid** act on **[[peripheral chemoreceptors]]** (such as the **carotid bodies**) to strongly stimulate the respiratory center, leading to increased **[[alveolar ventilation]]** (hyperventilation) to blow off CO2 and buffer the blood pH.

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
