---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 320
---

# Protein Kinase

### Protein Kinases in Glucose Metabolism

Protein kinases are essential regulatory enzymes that modify the activity of target proteins by transferring a phosphate group from [[Adenosine Triphosphate|ATP]] to specific amino acid residues (typically serine, threonine, or tyrosine). In the context of [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]], they act as the intracellular effectors of major metabolic hormones like [[glucagon]], [[epinephrine]], and [[insulin]], orchestrating the switch between glucose storage, glucose utilization, and glucose production.

#### 1. [[Protein Kinase|Protein Kinase A]] (PKA) / cAMP-Dependent Protein Kinase
PKA is the primary mediator of the fasting state and stress responses, mobilizing stored energy and initiating glucose synthesis. 
*   **Activation:** The binding of glucagon or epinephrine to [[G Proteins|G protein-coupled receptors]] on the [[plasma membrane]] activates adenylate cyclase, which converts ATP to [[cyclic AMP]] (cAMP). Elevated intracellular cAMP binds to the regulatory subunits of PKA, releasing and activating its catalytic subunits.
*   **Role in Glycogen Metabolism:** PKA directly phosphorylates and inactivates [[glycogen synthase]], halting [[glycogenesis]]. Simultaneously, PKA phosphorylates and activates [[phosphorylase kinase]], which subsequently phosphorylates and activates [[glycogen phosphorylase]] to rapidly trigger [[glycogenolysis]].
*   **Role in Glycolysis and Gluconeogenesis:** In the liver, PKA phosphorylates the bifunctional regulatory enzyme phosphofructokinase-2/fructose-2,6-bisphosphatase (PFK-2/FBPase-2). This phosphorylation inactivates its kinase domain and activates its phosphatase domain, leading to a sharp decline in the levels of fructose 2,6-bisphosphate. The loss of this critical allosteric activator inhibits phosphofructokinase-1 (halting [[glycolysis]]) and disinhibits fructose 1,6-bisphosphatase (stimulating [[gluconeogenesis]]). PKA also phosphorylates and inactivates the hepatic isozyme of pyruvate kinase (Pyruvate Kinase L), preventing the conversion of phosphoenolpyruvate to [[pyruvate]] to ensure substrates are diverted toward glucose synthesis.
*   **Role in Gene Expression:** PKA enters the nucleus to phosphorylate the cAMP response element-binding protein (CREB). Phosphorylated CREB binds to the cAMP response element (CRE) on DNA, upregulating the transcription of gluconeogenic genes such as [[phosphoenolpyruvate carboxykinase]] (PEPCK).

#### 2. Protein Kinase B (PKB) / Akt
PKB is a central serine/threonine kinase in the insulin signaling pathway, mediating the effects of the well-fed state.
*   **Activation:** Insulin binding activates phosphoinositide 3-kinase (PI-3K), which generates lipid second messengers that recruit and activate PKB at the plasma membrane.
*   **Metabolic Effects:** PKB phosphorylates and inactivates glycogen synthase kinase 3 (GSK3). By inhibiting GSK3, PKB prevents the phosphorylation (and consequent inhibition) of glycogen synthase, thereby shifting the balance toward active glycogen synthase and favoring glycogen synthesis. PKB also promotes the translocation of [[Glucose Transporters|GLUT4]] transporters to the cell surface in skeletal muscle and adipose tissue, facilitating glucose uptake.

#### 3. AMP-Activated Protein Kinase (AMPK)
AMPK functions as the central cellular energy sensor.
*   **Activation:** It is activated by a high ratio of Adenosine monophosphate to ATP (signaling energy depletion) and by physiological stress such as [[Glycogenesis\|exercise]].
*   **Metabolic Effects:** AMPK fosters an immediate switch toward ATP-generating pathways. It enhances glucose uptake and glycolysis in working muscles, upregulates [[Hepatic Fatty Acid Oxidation|fatty acid oxidation]], and suppresses energy-consuming anabolic processes like gluconeogenesis, [[lipogenesis]], and protein synthesis. 

#### 4. Phosphorylase Kinase
This specific kinase serves as a critical intermediary in glycogen degradation.
*   **Dual Activation:** It is activated via phosphorylation by PKA (in response to glucagon or epinephrine) and allosterically by binding $Ca^{2+}$ to its [[calmodulin]] subunit (during [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]). 
*   **Metabolic Effects:** Once active, it phosphorylates glycogen phosphorylase b (inactive) to form glycogen phosphorylase a (active), driving the breakdown of [[glycogen]] into glucose-1-phosphate.

> [!warning] Diagram Alert
> Flowchart demonstrating the cAMP-dependent Protein Kinase A (PKA) cascade, starting from Glucagon/Epinephrine binding to their G-protein coupled receptors, leading to the phosphorylation of target enzymes in glycogenolysis and gluconeogenesis

### Summary of Kinase Actions in Glucose Metabolism

| Kinase | Primary Activator | Major Target Enzyme(s) | Metabolic Outcome |
| :--- | :--- | :--- | :--- |
| **Protein Kinase A (PKA)** | Elevated cAMP (via Glucagon/Epinephrine) | Glycogen Synthase (inactivates)<br>Phosphorylase Kinase (activates)<br>PFK-2/FBPase-2 (inactivates kinase domain)<br>Pyruvate Kinase L (inactivates) | Halts glycogenesis & glycolysis<br>Stimulates glycogenolysis & gluconeogenesis |
| **Protein Kinase B (PKB/Akt)** | Insulin (via PI-3K pathway) | Glycogen Synthase Kinase 3 (inactivates)<br>GLUT4 vesicles (promotes translocation) | Stimulates glycogenesis<br>Increases glucose uptake |
| **AMP-Activated Protein Kinase (AMPK)** | Elevated AMP, Exercise | Multiple metabolic enzymes | Stimulates glucose uptake and catabolism<br>Inhibits gluconeogenesis |
| **Phosphorylase Kinase** | PKA, $Ca^{2+}$ | Glycogen Phosphorylase (activates) | Stimulates glycogenolysis |

### Clinical Mnemonics 

*   **P**rotein **K**inase **A**ctions: **PKA** **P**hosphorylates to **P**roduce **P**lasma glucose! (PKA drives pathways that release glucose into the blood, like glycogenolysis and gluconeogenesis).
*   **"Hungry for Phosphates vs. Full and Lazy"**: 
    *   In the *fasting* state (Glucagon/Epinephrine), enzymes are "hungry" and grab phosphates (**Phosphorylation** via Kinases activates catabolism). 
    *   In the *fed* state (Insulin), enzymes are "full and lazy", dropping their phosphates (**Dephosphorylation** via Phosphatases activates anabolism).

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
