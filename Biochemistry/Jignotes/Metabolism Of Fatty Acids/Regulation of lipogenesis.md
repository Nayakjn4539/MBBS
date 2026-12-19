---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 364
---

# Regulation of lipogenesis

### Overview of Lipogenesis Regulation
[[Lipogenesis]] (de novo fatty acid synthesis) primarily occurs in the [[cytosol]] of the liver, adipose tissue, and lactating mammary glands. The regulation ensures that synthesis is highly active in the well-fed state (when energy and carbohydrate precursors are abundant) and suppressed during fasting or starvation (when the body relies on lipid mobilization and beta oxidation). 

The principal regulatory point is the irreversible, committed step catalyzed by the enzyme **[[Acetyl-CoA Carboxylase]] (ACC)**, which converts Acetyl-CoA into Malonyl-CoA. The regulation of Acetyl-CoA Carboxylase and Fatty Acid Synthase (FAS) operates through three primary mechanisms: **allosteric control**, **covalent modification**, and **transcriptional regulation**.

> [!warning] Diagram Alert
> flowchart showing hormonal and allosteric regulation of Acetyl-CoA Carboxylase in lipogenesis

---

### 1. Short-Term Regulation: Allosteric Modifiers
Acetyl-CoA Carboxylase exists as an inactive protomer (monomer) or an active polymer. Allosteric effectors act rapidly to shift this equilibrium.

*   **Allosteric Activator:** **[[Citrate]]**
    *   In the well-fed state, a high [[Adenosine Triphosphate|ATP]]/[[Adenosine Diphosphate\|ADP]] ratio inhibits the [[Citric Acid Cycle\|TCA cycle]] (specifically [[Isocitrate dehydrogenase]]), leading to an accumulation of mitochondrial citrate. 
    *   Citrate translocates to the cytosol and acts as a powerful feed-forward allosteric activator, promoting the polymerization of Acetyl-CoA Carboxylase into its fully active form.
*   **Allosteric Inhibitor:** **Palmitoyl-CoA** (and other long-chain acyl-CoA molecules)
    *   Palmitoyl-CoA is the end product of the Fatty Acid Synthase complex. 
    *   It acts as a feedback inhibitor by causing the depolymerization of the active Acetyl-CoA Carboxylase polymer back into inactive monomers.

> **Mnemonic:** 
> **C**itrate **C**reates (activates synthesis), **P**almitate **P**revents (inhibits synthesis).

---

### 2. Short-Term Regulation: Covalent Modification
Covalent regulation is governed by the prevailing hormonal milieu, primarily the ratio of [[Insulin]] to [[Glucagon]]. The enzyme is active in its *dephosphorylated* state and inactive in its *phosphorylated* state.

*   **Inactivation via Phosphorylation (Fasting State):**
    *   **Glucagon** and **[[Epinephrine]]** bind to cell surface receptors, elevating intracellular [[cyclic AMP]] (cAMP) and activating [[Protein Kinase|Protein Kinase A]] (PKA).
    *   Additionally, cellular energy depletion (high AMP levels) activates **AMP-activated protein kinase (AMPK)**. 
    *   Both PKA and AMPK phosphorylate and *inactivate* Acetyl-CoA Carboxylase, immediately halting fatty acid synthesis to conserve energy.
*   **Activation via Dephosphorylation (Fed State):**
    *   **Insulin** is secreted in response to high [[Blood glucose homeostasis|blood glucose]]. 
    *   It activates specific protein phosphatases (like Protein Phosphatase 2A / PP2A), which remove the phosphate groups from Acetyl-CoA Carboxylase, thereby restoring its catalytic activity. 
    *   Insulin also promotes glucose entry into cells, providing the necessary substrates for lipogenesis.

| Enzyme State | Phosphorylation Status | Regulatory Hormones | Metabolic Activity |
| :--- | :--- | :--- | :--- |
| **Active** | Dephosphorylated | Insulin (High) | Increased Lipogenesis |
| **Inactive** | Phosphorylated | Glucagon, Epinephrine (High) | Decreased Lipogenesis |

---

### 3. Long-Term Regulation: Gene Expression (Transcriptional Control)
Changes in nutritional status modulate the actual synthesis and degradation rates of lipogenic enzymes (e.g., Acetyl-CoA Carboxylase, Fatty Acid Synthase, ATP-citrate lyase, and Malic enzyme) over hours to days.

*   **Upregulation (Fed/High-Carbohydrate Diet):**
    *   Prolonged consumption of excess calories or high-carbohydrate/low-fat diets induces the synthesis of lipogenic enzymes.
    *   **Sterol regulatory element-binding protein-1c (SREBP-1c):** Activated by Insulin. Once cleaved and active, it moves to the nucleus and promotes transcription of genes for Acetyl-CoA Carboxylase, Fatty Acid Synthase, and [[Glycolysis|Glucokinase]].
    *   **Carbohydrate response element-binding protein (ChREBP):** Activated by high intracellular glucose levels (specifically via xylulose 5-phosphate, an intermediate of the [[Energetics of HMP Shunt Pathway|Pentose Phosphate Pathway]], which activates PP2A to dephosphorylate ChREBP). Active ChREBP enters the nucleus to turn on lipogenic gene expression.
*   **Downregulation (Fasting/High-Fat Diet):**
    *   Fasting, high-fat diets, and dietary [[Lipid Chemistry|polyunsaturated fatty acids]] (PUFAs) decrease the transcription of these enzymes. 
    *   Glucagon depresses the synthesis of SREBP-1c, while PUFAs suppress lipogenic genes via interaction with **Peroxisome proliferator-activated receptors (PPARs)**.

---

### 4. Availability of Substrates and Cofactors
For lipogenesis to proceed, adequate building blocks and reducing equivalents must be present:
*   **Acetyl-CoA Supply:** Excess glucose undergoes glycolysis to form [[pyruvate]], which enters the mitochondria and is converted to Acetyl-CoA. Since Acetyl-CoA cannot cross the mitochondrial membrane, it condenses with [[Oxaloacetate]] to form Citrate. The citrate cleavage pathway (via ATP-citrate lyase) then liberates Acetyl-CoA into the cytosol.
*   **[[NADPH]] Supply:** Reductive synthesis requires massive amounts of NADPH. Approximately 50-60% is supplied by the **[[Hexose Monophosphate Shunt]]** (HMP Shunt / Pentose Phosphate Pathway). The remainder is supplied by the cytosolic **Malic enzyme** reaction, which converts malate to pyruvate.

---

### 5. Prevention of Futile Cycling: Integration with Beta-Oxidation
The body prevents the simultaneous synthesis and degradation of fatty acids (a futile cycle) through cross-regulation involving **Malonyl-CoA**.

*   **Mechanism:** Malonyl-CoA, the immediate product of the Acetyl-CoA Carboxylase reaction, is a potent inhibitor of **Carnitine Palmitoyltransferase I (CPT-I)**.
*   **Effect:** When lipogenesis is active (high Malonyl-CoA), CPT-I is blocked, preventing newly synthesized long-chain fatty acids from entering the mitochondrial matrix for beta oxidation. During fasting, Malonyl-CoA levels drop, relieving this inhibition and allowing lipid mobilization and beta oxidation to proceed.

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
