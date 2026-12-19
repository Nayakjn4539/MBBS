---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 716
---

# Interdigestive Metabolic Phase

### Interdigestive Metabolic Phase (Fasting Phase) of Carbohydrate Metabolism

During the interdigestive phase (also known as the fasting phase), the body transitions from storing ingested nutrients to mobilizing stored energy to maintain cellular function and survive. The actions of [[Bilirubin Metabolism\|hepatocytes]], skeletal myocytes, and adipocytes become highly integrated to maintain adequate [[Blood glucose homeostasis|blood glucose levels]] while providing alternative energy substrates for specific cell types. 

#### Primary Objectives
1. **Maintain Blood Glucose**: Ensure circulating glucose remains above 60 mg/dL to supply obligatory glucose-dependent cells, primarily the [[central nervous system]] (CNS) and [[Red Cells|erythrocytes]] (which lack [[mitochondria]]).
2. **Glucose Sparing**: Shift non-obligatory glucose consumers (e.g., skeletal muscle, adipose tissue) toward utilizing alternative fuels like [[free fatty acids]] (FFAs) and [[ketone bodies]] (KBs).

#### Hormonal Regulation
Metabolism during this phase is driven by a stark shift in the [[insulin-glucagon ratio]]:
*   ***Decreased***: [[Insulin]] drops to low levels, allowing for catabolic metabolic adaptations.
*   ***Increased***: Counterregulatory hormones are secreted to oppose insulin and mobilize energy stores. 

**Mnemonic to remember Counterregulatory Hormones:**
*“**G**lucose **C**an **E**levate **N**ow **G**reatly”*
*   **G**lucagon
*   **C**ortisol
*   **E**pinephrine
*   **N**orepinephrine
*   **G**rowth Hormone

---

### Key Metabolic Processes

> [!warning] Diagram Alert
> flowchart showing integration of hepatic glucose production lipolysis and ketogenesis during the fasting phase

#### 1. Hepatic Glucose Production
The liver is the primary organ responsible for defending blood glucose levels during the fasting state. It achieves this via two main pathways:

##### A. [[Glycogenolysis]] (Rapid Phase)
*   **Mechanism:** The rapid catabolic breakdown of stored hepatic glycogen into glucose-6-phosphate (G6P).
*   **Key Enzyme:** Hepatocytes express glucose-6-phosphatase (G6Pase), which converts G6P back into free [[glucose]].
*   **Transport:** Free glucose exits the hepatocyte into the bloodstream via bidirectional [[Glucose Transporters|GLUT2]] transporters.
*   **Duration:** Provides a relatively short-term supply of glucose (depleted within 12–24 hours).

##### B. [[Gluconeogenesis]] (Slower, Sustained Phase)
*   **Mechanism:** The de novo synthesis of glucose from non-carbohydrate precursors.
*   **Precursors utilized:** 
    *   Lactate (from erythrocytes and exercising muscle)
    *   [[Glycerol]] (released from adipocyte [[lipolysis]])
    *   Gluconeogenic [[amino acids]] (from protein degradation in skeletal muscle)
*   **Key Fasting Enzymes Upregulated:** Fructose-1,6-bisphosphatase, pyruvate carboxylase, and [[phosphoenolpyruvate carboxykinase]] (PEPCK).
*   **Hormonal action:** [[Glucagon]] stimulates gluconeogenesis reaching a peak on the third day of a fast.

#### 2. Glucose Sparing and Lipolysis
To prevent rapid depletion of glucose reserves, tissues capable of utilizing other fuels switch their metabolism.

*   **Adipose Tissue Breakdown:** Low insulin and high [[catecholamines]] promote catabolic adipocyte metabolism, triggering lipolysis of stored [[triglycerides]].
*   **Release of Metabolites:** This lipolytic process releases free fatty acids (FFAs) and glycerol into the bloodstream.
*   **Fuel Substitution:** Skeletal muscle and the liver shift to oxidizing FFAs for ATP synthesis.
*   **Receptor shift:** During the fasting phase, the insulin-dependent GLUT4 transporter in skeletal muscle and adipocytes moves to an inactive intracellular state, restricting glucose entry into these tissues and "sparing" it for the brain.

#### 3. [[Ketogenesis]]
As the fasting phase extends, the liver begins converting fat into ketone bodies (KBs) to supply energy to the brain and other tissues.

*   **Process:** Hepatocytes import large amounts of FFAs and undergo [[beta-oxidation]] to produce [[Acetyl-CoA carboxylase|acetyl CoA]]. 
*   **Metabolic Shift:** The massive accumulation of intramitochondrial acetyl CoA inhibits the conversion of pyruvate to acetyl CoA and instead channels acetyl CoA into the synthesis of ketone bodies.
*   **Prolonged Fasting Adaptation:** While the central nervous system normally relies exclusively on glucose, after several days of fasting, it adapts to utilize KBs for energy, further reducing the body's overall demand for glucose and preserving skeletal muscle protein.

---

### Summary Table: Cellular Fuel Dynamics in Fasting

| Tissue Type | Primary Fuel Source During Fasting | Metabolic Actions Undertaken |
| :--- | :--- | :--- |
| **Hepatocytes** (Liver) | Free fatty acids (FFAs) | Glycogenolysis, Gluconeogenesis, Ketogenesis |
| **Adipocytes** (Fat) | Minimal (exports fuel) | Lipolysis (exports FFAs and glycerol) |
| **Skeletal Myocytes** | Free fatty acids, Ketone bodies | Protein degradation (exports amino acids), shifts away from glucose |
| **Central Nervous System** | Glucose (early), Ketone bodies (prolonged) | Constant ATP consumption; transitions to KBs to spare glucose |
| **Erythrocytes** | Glucose (strictly) | Anaerobic [[glycolysis]] (exports lactate) |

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
