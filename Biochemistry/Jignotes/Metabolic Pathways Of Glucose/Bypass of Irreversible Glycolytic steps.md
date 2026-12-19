---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 307
---

# Bypass of Irreversible Glycolytic steps

In [[gluconeogenesis]], the synthesis of [[glucose]] from non-carbohydrate precursors requires circumventing three physiologically irreversible steps of [[glycolysis]]. Because the overall equilibrium of glycolysis strongly favors [[pyruvate]] formation, these three roadblocks must be bypassed using four unique gluconeogenic enzymes that energetically favor glucose synthesis.

### 1. Bypass of Pyruvate Kinase (Step 10 of Glycolysis)
The conversion of pyruvate to phosphoenolpyruvate (PEP) is highly endergonic and cannot be achieved by reversing pyruvate kinase. It is instead accomplished in two steps taking place across two cellular compartments. 

**A. Conversion of Pyruvate to Oxaloacetate**
*   **Enzyme:** **Pyruvate carboxylase**.
*   **Location:** [[Mitochondria]].
*   **Reaction:** Pyruvate is carboxylated to [[oxaloacetate]] (OAA).
*   **Requirements:** Requires [[Adenosine Triphosphate|ATP]], $CO_2$, and the coenzyme [[Vitamin B7\|biotin]] (Vitamin B7).
*   **Regulation:** This enzyme is allosterically activated by [[Acetyl-CoA carboxylase|acetyl-CoA]], which signals an abundance of energy and diverts pyruvate away from the [[citric acid cycle]] toward glucose synthesis.

*The Malate Shuttle:* Because the inner mitochondrial membrane is impermeable to oxaloacetate, it must be temporarily reduced to malate by mitochondrial **malate dehydrogenase**. Malate crosses into the [[cytosol]] and is re-oxidized back to oxaloacetate by cytosolic **malate dehydrogenase**, a process that conveniently moves [[NADH]] (required for later steps of gluconeogenesis) into the cytosol.

**B. Conversion of Oxaloacetate to Phosphoenolpyruvate**
*   **Enzyme:** **[[Phosphoenolpyruvate carboxykinase]]** (PEPCK).
*   **Location:** Cytosol (primarily).
*   **Reaction:** Oxaloacetate is simultaneously decarboxylated and phosphorylated to yield phosphoenolpyruvate. 
*   **Requirements:** Driven by the hydrolysis of GTP.

> [!warning] Diagram Alert
> Flowchart demonstrating the conversion of pyruvate to phosphoenolpyruvate via oxaloacetate, including the intermediate malate shuttle between the mitochondria and cytosol

### 2. Bypass of Phosphofructokinase-1 (Step 3 of Glycolysis)
The dephosphorylation of fructose 1,6-bisphosphate back into fructose 6-phosphate bypasses the irreversible phosphofructokinase-1 (PFK-1) reaction.

*   **Enzyme:** **Fructose 1,6-bisphosphatase**.
*   **Location:** Cytosol.
*   **Regulation:** This is a major regulatory checkpoint in gluconeogenesis.
    *   *Inhibited by:* Adenosine monophosphate (signals low energy) and fructose 2,6-bisphosphate (a potent allosteric regulator that simultaneously activates glycolysis).
    *   *Activated by:* High ATP levels. 

### 3. Bypass of Hexokinase / Glucokinase (Step 1 of Glycolysis)
The final roadblock is the dephosphorylation of glucose 6-phosphate to release free glucose into the bloodstream.

*   **Enzyme:** **Glucose 6-phosphatase**.
*   **Location:** Anchored in the membrane of the [[Cytoplasm and its organelles|smooth endoplasmic reticulum]] (SER). The substrate must be transported into the SER lumen by a specific translocase.
*   **Tissue Distribution:** Crucially, this enzyme is present only in the liver and [[kidney]]. It is completely absent in skeletal muscle and adipose tissue; therefore, muscle glycogen cannot directly contribute free glucose to the systemic circulation.
*   **Clinical Correlation:** An inherited deficiency of glucose 6-phosphatase or its transporter results in **[[von Gierke Disease|Von Gierke's disease]]** (Type Ia or Ib Glycogen Storage Disease), characterized by severe fasting [[Hypoglycemia in neonate\|hypoglycemia]].

### Summary of Irreversible Bypasses

| Glycolysis Enzyme (Irreversible) | Gluconeogenesis Bypass Enzyme(s) | Energy Consumed / Requirements |
| :--- | :--- | :--- |
| **Pyruvate kinase** | **Pyruvate carboxylase** <br> **Phosphoenolpyruvate carboxykinase** (PEPCK) | ATP, Biotin, $CO_2$ <br> GTP |
| **Phosphofructokinase-1** | **Fructose 1,6-bisphosphatase** | None (Hydrolysis reaction) |
| **[[Hexokinase]] / [[Glycolysis\|Glucokinase]]** | **Glucose 6-phosphatase** | None (Hydrolysis reaction) |

### Energetics of the Bypass Reactions
Synthesizing glucose is an energetically expensive process. To generate one molecule of glucose from two molecules of pyruvate, the cell must expend:
*   **4 ATP** (2 at the pyruvate carboxylase step and 2 at the phosphoglycerate kinase step).
*   **2 GTP** (at the PEPCK step).
*   **2 NADH** (at the glyceraldehyde 3-phosphate dehydrogenase step).

> **Mnemonic to remember Gluconeogenic Bypass Enzymes:**
> "**P**repare **P**artial **F**uel for **G**lucose!"
> **P** = **P**yruvate carboxylase
> **P** = **P**EPCK
> **F** = **F**ructose 1,6-bisphosphatase
> **G** = **G**lucose 6-phosphatase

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
