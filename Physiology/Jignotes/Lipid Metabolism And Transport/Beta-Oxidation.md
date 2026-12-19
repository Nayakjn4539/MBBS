---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 734
---
# Beta-Oxidation

### **Overview of Beta-Oxidation**
Beta-oxidation is the primary metabolic pathway for the catabolism of [[fatty acids]]. Through this process, fatty acid molecules are sequentially broken down to generate [[Acetyl-CoA carboxylase|acetyl-CoA]], which then enters the [[citric acid cycle]] (Krebs cycle) to yield [[adenosine triphosphate]] (ATP). It also generates reducing equivalents ([[NADH]] and FADH2) that donate electrons to the [[electron transport chain]] for [[Oxidative Phosphorylation\|oxidative phosphorylation]].

> [!warning] Diagram Alert
> Flowchart illustrating the movement of fatty acyl CoA into the mitochondrion via the carnitine shuttle, followed by the cycle of beta-oxidation producing Acetyl-CoA, NADH, and FADH2

---

### **Sites of Beta-Oxidation**
The pathway is localized to different cellular compartments depending on the carbon-chain length of the fatty acids:
1. **[[Mitochondria]]**: The major site for the oxidation of short, medium, and long-chain fatty acids.
2. **[[Peroxisomes]] (Microbodies)**: The exclusive site for the initial oxidation of [[very long chain fatty acids]] (VLCFAs).

---

### **Mitochondrial Beta-Oxidation**
Mitochondrial beta-oxidation is most active during the fasting phase, providing a crucial energy source when carbohydrate availability is low.

#### **1. Activation of Fatty Acids**
*   Fatty acids in the cytoplasm cannot cross the mitochondrial membrane directly.
*   They must first be activated by attachment to Coenzyme A to form fatty acyl-CoA. 

#### **2. Transport: The Carnitine Shuttle**
*   The inner mitochondrial membrane is impermeable to long-chain fatty acyl-CoA.
*   **CPT1 (Carnitine palmitoyltransferase 1)**, located on the outer mitochondrial membrane, catalyzes the transfer of the fatty acyl group to carnitine, allowing it to enter the mitochondria.
*   **Metabolic Regulation:** CPT1 is the rate-limiting enzyme. During the digestive (fed) phase, high levels of [[insulin]] stimulate the production of malonyl CoA. Malonyl CoA strongly inhibits CPT1, preventing newly synthesized fatty acids from undergoing futile oxidation. During fasting, [[glucagon]] levels rise, malonyl CoA levels fall, and CPT1 becomes active.

> **Mnemonic:** 
> **"Carnitine causes Carnage to fat"** - The **Carnitine** shuttle brings fat into the mitochondria where it gets destroyed (oxidized). 
> **"Malonyl causes Melancholy"** - Malonyl CoA makes CPT1 sad (inhibits it), preventing fat burning.

#### **3. The Beta-Oxidation Cycle**
Once inside the mitochondrial matrix, fatty acyl-CoA undergoes a repeating cycle of four reactions (Oxidation, Hydration, Oxidation, Cleavage).
*   Each cycle shortens the fatty acid chain by 2 carbons.
*   **Products per cycle:** One molecule of acetyl-CoA, one NADH, and one FADH2.
*   **Fate of Acetyl-CoA:** In the liver, acetyl-CoA generated from beta-oxidation can either enter the citric acid cycle or be shunted into the synthesis of [[ketone bodies]] (ketogenesis) to fuel the [[central nervous system]] during starvation.

---

### **Peroxisomal Beta-Oxidation**
Peroxisomes are required for the catabolism of very long chain fatty acids (VLCFAs), typically those containing 22 or more carbons, which are too bulky to enter the mitochondria directly.

*   **Mechanism:** VLCFAs undergo beta-oxidation in the peroxisomes until they are reduced to medium-chain or short-chain fatty acids, which are then transported to the mitochondria for complete oxidation.
*   **Byproducts:** Unlike mitochondrial oxidation, the initial dehydrogenation step in peroxisomes transfers electrons directly to oxygen, generating **[[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]]** (H2O2), a toxic free radical.
*   **Neutralization:** Peroxisomes contain the enzyme **[[catalase]]**, which rapidly degrades the generated hydrogen peroxide into water and oxygen, protecting the cell from oxidative damage. 

---

### **Clinical Disorders of Lipid Oxidation**
Pathologies typically arise from enzymatic or transporter defects involving the peroxisomes or the carnitine shuttle.

| Disease/Syndrome | Pathophysiology | Clinical Features |
| :--- | :--- | :--- |
| **[[Peroxisomes\|Zellweger syndrome]]** | Autosomal recessive mutation in *PEX* genes leading to defective peroxisome biogenesis (absence of functional peroxisomes). | Severe accumulation of very long chain fatty acids; neurological impairment, hepatomegaly, fatal in infancy. |
| **X-linked Adrenoleukodystrophy** | Defect in peroxisomal transport proteins for VLCFAs. | Accumulation of VLCFAs in the brain and adrenal glands; progressive neurological impairment and adrenal insufficiency. |
| **Refsum's disease** | Defect in **phytanyl CoA hydroxylase**, leading to defective alpha-oxidation of branched-chain fatty acids. | Accumulation of phytanic acid; polyneuropathy, cerebellar ataxia, retinitis pigmentosa. |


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
