---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 372
---

# Hormone-sensitive Lipase

### Hormone-Sensitive Lipase (HSL)

Hormone-sensitive lipase (HSL) is a critical intracellular enzyme primarily located in adipose tissue. It plays a central role in the mobilization of fats by catalyzing the hydrolysis of stored triacylglycerol (TAG) into [[free fatty acids]] (FFA) and [[glycerol]] during states of energy deprivation, such as fasting, starvation, or stress.

#### Key Functions and Biochemical Reactions
*   **Primary Action:** It hydrolyzes the ester bonds of triacylglycerol stored in adipocytes.
*   **Sequential Degradation:** HSL specifically removes [[fatty acids]] from carbon 1 and carbon 3 of the TAG molecule, converting it sequentially into diacylglycerol (DAG) and then monoacylglycerol (MAG).
*   *Note:* The final fatty acid on carbon 2 is removed by a separate enzyme, monoacylglycerol lipase.

> [!warning] Diagram Alert
> flowchart showing the sequential hydrolysis of triacylglycerol to free fatty acids and glycerol by hormone sensitive lipase and monoacylglycerol lipase in an adipocyte

#### Hormonal Regulation (Covalent Modification)
The activity of HSL is tightly controlled by hormones based on the body's fed or fasting state. It is regulated via **reversible covalent modification**:
*   **Active State:** Phosphorylated form.
*   **Inactive State:** Dephosphorylated form.

**1. Activators (Promote Lipolysis)**
These hormones act during fasting, exercise, or stress. They bind to cell surface receptors, activating adenylate cyclase to increase intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] levels. This activates cAMP-dependent protein kinase (Protein Kinase A), which phosphorylates and turns **ON** HSL.
*   [[Glucagon]]
*   [[Epinephrine]] and [[Norepinephrine]] (Catecholamines)
*   [[Adrenocorticotropic hormone]] (ACTH)
*   [[Thyroid-stimulating hormone]] (TSH)
*   [[Growth hormone]]
*   [[Glucocorticoids]] (e.g., Cortisol)
*   [[Thyroid hormones]]

**2. Inhibitors (Suppress Lipolysis)**
These agents lower cAMP levels (e.g., by activating phosphodiesterase) or promote the action of protein phosphatase, which dephosphorylates and turns **OFF** HSL.
*   [[Insulin]] (Primary inhibitor during the well-fed state)
*   Nicotinic acid (Niacin)
*   Prostaglandin E1

> **Mnemonic for HSL Inhibitors:**
> Remember **"PIN"** keeps the fat pinned inside the cell!
> **P** = Prostaglandin E1
> **I** = Insulin
> **N** = Nicotinic acid

#### Fate of Lipolysis Products
Once hormone-sensitive lipase breaks down TAG, the products are released into the blood and have distinct metabolic fates:
1.  **Free Fatty Acids (FFA):** They are hydrophobic and diffuse into the blood where they bind to [[Albumin\|serum albumin]]. They are transported to peripheral tissues (such as skeletal muscle, cardiac muscle, and the liver) where they undergo [[beta-oxidation]] to generate [[Adenosine Triphosphate|ATP]].
2.  **Glycerol:** Adipose tissue lacks the enzyme glycerol kinase. Therefore, glycerol cannot be utilized locally. It travels through the blood to the liver, where it is phosphorylated into glycerol 3-phosphate and serves as a major substrate for [[gluconeogenesis]] (glucose synthesis) during starvation.

#### Comparison: Hormone-Sensitive Lipase vs. [[Lipoprotein Lipase]]
Students frequently confuse these two lipases. Understanding their differences is high-yield for examinations.

| Feature | Hormone-Sensitive Lipase (HSL) | Lipoprotein Lipase (LPL) |
| :--- | :--- | :--- |
| **Location** | Intracellular (inside adipocytes) | Extracellular (attached to capillary walls of muscle and adipose) |
| **Primary Substrate** | Stored endogenous triacylglycerol | Dietary and hepatic triacylglycerol in [[chylomicrons]] and [[Very low density Lipoprotein\|VLDL]] |
| **Function** | **Mobilizes** fat (Lipolysis) | **Stores** fat or provides FFA for immediate local use |
| **Fed / Fasting State** | Highly active during **Fasting** | Highly active during **Fed State** (in adipose) |
| **Hormonal Control** | Activated by Glucagon/Epinephrine; Inhibited by Insulin | Activated by Insulin (in adipose); Requires [[Apolipoproteins\|Apolipoprotein C-II]] as a cofactor |

#### Clinical Correlations
*   **[[Diabetic Ketoacidosis]] (DKA):** In uncontrolled Type 1 [[Diabetes mellitus]], the severe lack of insulin combined with high glucagon causes HSL to remain constantly active (uninhibited). This leads to a massive, unregulated mobilization of free fatty acids into the blood. The liver is overwhelmed by these fatty acids, shifting them into [[ketogenesis]] and causing life-threatening [[Metabolic Acidosis|ketoacidosis]].
*   **Therapeutic Use of Niacin:** Nicotinic acid (Niacin) strongly inhibits HSL. By locking TAG inside the adipose tissue, it reduces the flow of free fatty acids to the liver. This decreases hepatic VLDL synthesis, subsequently lowering plasma [[Low Density Lipoprotein|LDL]] levels, making it a useful treatment for [[hypertriglyceridemia]] and [[Hyperlipidemia\|dyslipidemia]].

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
