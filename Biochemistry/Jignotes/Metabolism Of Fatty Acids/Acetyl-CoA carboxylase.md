---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 363
Date: 2026-09-18
Time: 19:14
video link:
---

# Acetyl-CoA carboxylase

### Acetyl-CoA Carboxylase (ACC)

Acetyl-CoA carboxylase is the key regulatory and rate-limiting enzyme in de novo [[Lipogenesis|fatty acid synthesis]] (lipogenesis). It operates in the [[cytosol]] of lipogenic tissues such as the liver, lactating mammary glands, and adipose tissue. 

#### Reaction Catalyzed
The enzyme catalyzes the irreversible carboxylation of Acetyl-CoA to form Malonyl-CoA. This is the committed step in the synthesis of fatty acids. 

*   **Overall Reaction:** 
    Acetyl-CoA + ATP + HCO3- $\rightarrow$ Malonyl-CoA + ADP + Pi

#### Cofactor Requirements
To carry out this carboxylation reaction, Acetyl-CoA carboxylase has an absolute requirement for three key components:
*   **A**TP (provides energy for the reaction)
*   **B**iotin ([[Vitamin B7]]), which acts as a covalently bound prosthetic group
*   **C**O2 (provided in the form of bicarbonate, HCO3-)
*   It also requires Manganese (Mn2+) as a mineral cofactor.

> **Mnemonic:** Remember **ABC** for carboxylase enzymes $\rightarrow$ **A**TP, **B**iotin, **C**O2. 

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of Acetyl-CoA to Malonyl-CoA by Acetyl-CoA carboxylase, showing the input of ATP, Biotin, and CO2

#### Mechanism of Action
In humans, Acetyl-CoA carboxylase is a single multifunctional polypeptide containing multiple domains. The carboxylation occurs in two distinct steps:
1.  **Carboxylation of Biotin:** Biotin is carboxylated at the expense of ATP to form a carboxy-biotin-enzyme intermediate. 
2.  **Transcarboxylation:** The carboxyl group is transferred from the biotin ring to Acetyl-CoA, successfully producing Malonyl-CoA.

---

### Regulation of Acetyl-CoA Carboxylase

Because it governs the committed step of fatty acid synthesis, Acetyl-CoA carboxylase is tightly regulated via three distinct mechanisms: allosteric regulation, covalent modification, and altered gene expression.

#### 1. Allosteric Regulation
The enzyme exists in an inactive protomeric (monomeric) state and an active polymeric state.
*   **Allosteric Activator ([[Citrate]]):** Citrate promotes the polymerization of the enzyme, transforming it into its fully active form. This acts as a "feed-forward" activation because a high energy state pushes citrate out of the mitochondria into the cytosol to serve as a precursor for Acetyl-CoA.
*   **Allosteric Inhibitor (Palmitoyl-CoA / Long-chain acyl-CoA):** The end product of fatty acid synthesis, Palmitoyl-CoA, promotes depolymerization of the enzyme, reverting it to its inactive form (feedback inhibition).

#### 2. Covalent Modification (Hormonal Control)
Acetyl-CoA carboxylase is regulated by reversible phosphorylation triggered by hormones. 
*   **Active State:** The enzyme is *active* when it is **dephosphorylated**.
*   **Inactive State:** The enzyme is *inactive* when it is **phosphorylated**.

| Hormone/Signal | Mechanism | Effect on ACC |
| :--- | :--- | :--- |
| **[[Insulin]]** | Activates protein phosphatase, leading to **dephosphorylation** of the enzyme. | **Activation** (Increases fatty acid synthesis) |
| **[[Glucagon]] & [[Epinephrine]]** | Increase cAMP, activating [[Protein Kinase\|Protein Kinase A]] (PKA) which **phosphorylates** the enzyme. | **Inhibition** (Decreases fatty acid synthesis) |
| **High AMP levels** | Activates AMP-activated protein kinase (AMPK), which **phosphorylates** the enzyme. | **Inhibition** (Halts energy-consuming lipid synthesis during low energy states) |

#### 3. Long-Term Regulation (Induction and Repression)
Prolonged dietary changes alter the actual synthesis (gene expression) of the enzyme.
*   **Upregulation:** A prolonged high-calorie, high-carbohydrate diet stimulates the synthesis of ACC (mediated by Insulin via the transcription factor SREBP-1c and glucose via ChREBP).
*   **Downregulation:** A low-calorie diet, fasting, or a diet high in fats (especially polyunsaturated fatty acids) decreases the synthesis of the enzyme.

---

### Metabolic & Clinical Significance

#### Link to [[Beta-Oxidation]]
Malonyl-CoA, the direct product of the ACC reaction, is a potent inhibitor of Carnitine palmitoyltransferase-I (CPT-I). CPT-I is the gateway enzyme required to transport long-chain fatty acids into the mitochondria for beta-oxidation. Thus, when Acetyl-CoA carboxylase is active and fatty acid synthesis is occurring, the resulting high levels of Malonyl-CoA prevent simultaneous fatty acid degradation, preventing a futile cycle. 

#### Pharmacological Target: [[Anti-Diabetic Drugs|Metformin]]
Metformin, a first-line drug used in the treatment of [[Type 2 Diabetes Mellitus]], exerts part of its lipid-lowering effect via this enzyme. Metformin activates AMP-activated protein kinase (AMPK), which subsequently phosphorylates and inhibits Acetyl-CoA carboxylase. This lowers plasma triacylglycerol levels by inhibiting fatty acid synthesis and decreasing the expression of the ACC gene via reduction of SREBP-1c.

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
