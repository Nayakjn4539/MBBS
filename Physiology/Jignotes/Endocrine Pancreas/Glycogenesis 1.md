---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 929
---

# Glycogenesis 1

### Definition and Overview

**[[Glycogenesis]]** is the anabolic process of synthesizing **[[glycogen]]** (the primary storage form of carbohydrates in animals) from **[[glucose]]** molecules. 

*   **Primary Sites:** The process occurs predominantly in the **liver** and **skeletal muscle**. 
*   **Physiological Significance:** It serves to lower and stabilize **[[Blood glucose homeostasis|blood glucose]]** levels following a meal (the digestive or fed phase) and provides a vital energy reservoir that can be tapped into during fasting states or physical exertion.

### Endocrine Pancreatic Regulation

The **endocrine pancreas** regulates **glycogenesis** strictly through the opposing actions of its two major hormones: **[[insulin]]** and **[[glucagon]]**.

#### 1. Role of Insulin (The Anabolic Stimulator)
**Insulin** is secreted by the **[[beta cells]]** of the **[[islets of Langerhans]]** in response to high **plasma glucose** levels. It is the principal **anabolic hormone** of the body and the only hormone that robustly stimulates **glycogenesis**.

*   **Cellular Uptake of Glucose:** Insulin facilitates the entry of glucose into **skeletal muscle** and **adipose tissue** by stimulating the translocation and insertion of **[[Glucose Transporters|GLUT-4]]** transporters into the cell membrane. In the **liver**, glucose enters freely via insulin-independent **GLUT-2** transporters, but insulin maintains the concentration gradient by rapidly trapping glucose intracellularly.
*   **Enzymatic Activation & Repression:**
    *   Insulin induces the expression and activity of **glucokinase** (in the liver) and **[[hexokinase]]** (in muscle) to rapidly phosphorylate glucose into **glucose-6-phosphate**.
    *   It activates **[[glycogen synthase]]**, the rate-limiting enzyme responsible for building the glycogen polymer.
    *   Simultaneously, insulin inhibits **[[glycogen phosphorylase]]** (and other gluconeogenic enzymes), effectively halting the competing catabolic process of **[[glycogenolysis]]**.

> [!warning] Diagram Alert
> Flowchart illustrating the insulin signaling pathway starting from the insulin receptor through IRS, PI3K, and Akt, ultimately leading to the activation of glycogen synthase and the synthesis of glycogen

#### 2. Cellular Mechanism of Insulin-Induced Glycogenesis
The intracellular response triggered by insulin binding is a classic **tyrosine kinase receptor** signaling pathway:
1.  Insulin binds to the extracellular $\alpha$-subunits of the **insulin receptor**.
2.  This binding triggers autophosphorylation of the intracellular $\beta$-subunits, activating their intrinsic **[[BCR-ABL Tyrosine Kinase Inhibitors|tyrosine kinase]]** activity.
3.  **Insulin receptor substrates** (IRS proteins, such as IRS-1) are subsequently phosphorylated.
4.  This recruits and activates **phosphoinositide-3-kinase** (**PI3K**), which converts PIP2 to PIP3, subsequently activating **Akt protein kinase** (also known as **[[Protein Kinase|Protein Kinase B]]**).
5.  Akt orchestrates metabolic changes, including the activation of **protein phosphatases**. These phosphatases remove phosphate groups from target enzymesâ€”turning **ON** **glycogen synthase** and turning **OFF** **glycogen phosphorylase**.

#### 3. Role of Glucagon (The Catabolic Inhibitor)
**Glucagon** is secreted by the **[[alpha cells]]** of the pancreas during fasting states to prevent **[[Hypoglycemia in neonate|hypoglycemia]]**.
*   **Action:** Glucagon strongly inhibits hepatic **glycogenesis** while simultaneously promoting **glycogenolysis** (glycogen breakdown) and **[[gluconeogenesis]]** (synthesis of new glucose).
*   **Mechanism:** Glucagon binds to a **[[G Proteins|G-protein coupled receptor]]** on hepatocytes, activating **adenylate cyclase**, which rapidly increases intracellular **[[Adenylyl Cyclase-cAMP System\|cAMP]]**. High cAMP activates **protein kinase A** (**PKA**). PKA initiates a phosphorylation cascade that ultimately phosphorylates and *inactivates* **glycogen synthase**, while simultaneously activating **phosphorylase a** to break down glycogen.

### Summary of Hormonal Effects on Glycogenesis

| Hormone | Source | Target Tissue(s) | Effect on Glycogenesis | Key Molecular Action |
| :--- | :--- | :--- | :--- | :--- |
| **Insulin** | **Beta cells** (Pancreas) | Liver, Skeletal Muscle | **Strongly Stimulates** | Activates **glycogen synthase** via dephosphorylation (Akt pathway) |
| **Glucagon** | **Alpha cells** (Pancreas) | Liver | **Strongly Inhibits** | Inactivates **glycogen synthase** via phosphorylation (cAMP/PKA pathway) |
| **[[Epinephrine]]** | **[[Adrenal medulla]]** | Liver, Skeletal Muscle | **Inhibits** | Increases cAMP and intracellular Ca2+, activating phosphorylase and repressing synthesis |
| **[[Cortisol]]** | **[[Adrenal cortex]]** | Liver | **Stimulates** | Increases overall hepatic **glycogenesis** and **gluconeogenesis** simultaneously |

*(Note: While the pancreas is the primary regulator via insulin and glucagon, counter-regulatory hormones like epinephrine and cortisol also significantly impact glycogen stores.)*

### Easy Mnemonic
To easily remember the metabolic actions of Insulin (which include Glycogenesis), use the mnemonic **"INSULIN"**:
*   **I**nserts **GLUT-4** into cell membranes (skeletal muscle/adipose)
*   **N**et **anabolic hormone** (builds up storage)
*   **S**ynthesizes **glycogen** (**glycogenesis**)
*   **U**ses **glucose** (promotes **[[glycolysis]]**)
*   **L**ipogenesis promoted (fat synthesis)
*   **I**nhibits **glycogenolysis** and **gluconeogenesis**
*   **N**ucleic acid & protein synthesis stimulated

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
