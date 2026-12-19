---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 897
---

# StAR Protein

*Please note that specific information regarding the **StAR protein** is not from your provided sources, and you may want to independently verify that information. The supporting context regarding the **steroidogenesis pathway** and the enzyme **[[cholesterol desmolase]]** is directly supported by the provided text.*

### **Overview of the StAR Protein**
The **Steroidogenic Acute Regulatory protein (StAR)** is a critical, rapidly-acting transport protein found in steroid-producing cells, primarily within the **[[adrenal cortex]]** and **gonads**. 
*   **Core Function:** It facilitates the rapid transport of **free cholesterol** from the outer mitochondrial membrane to the inner mitochondrial membrane. 
*   **Significance:** This translocation is the true rate-limiting, acute step in overall **[[steroidogenesis]]**. 

### **Mechanism of Action in the Adrenal Gland**
The production of **adrenocortical hormones** (such as **[[cortisol]]**, **[[aldosterone]]**, and **[[Adrenal Hormones#Adrenal Androgens|adrenal androgens]]**) requires **[[cholesterol]]** as a fundamental precursor.

1. **Hormonal Stimulation:**
   * **[[Adrenocorticotropic Hormone|ACTH]]** (Adrenocorticotropic hormone) binds to its specific G-protein coupled receptor on the cell membrane of the **[[zona fasciculata]]** and **[[zona reticularis]]** cells.
2. **Second Messenger Cascade:**
   * Activation of **adenylyl cyclase** leads to an increase in intracellular **[[Adenylyl Cyclase-cAMP System|cAMP]]**.
   * Elevated **cAMP** activates **protein kinase A (PKA)**.
3. **Role of StAR:**
   * Activated **PKA** promotes the rapid synthesis and phosphorylation of the **StAR protein** *(external knowledge)*.
   * **Free cholesterol** is mobilized from intracellular **lipid droplets**.
   * The **StAR protein** acts as a shuttle, actively pulling the **free cholesterol** across the aqueous intermembrane space into the inner mitochondrial membrane *(external knowledge)*. 
4. **Enzymatic Conversion:**
   * Once safely inside the inner mitochondrial membrane, the enzyme **cholesterol desmolase** (also known as CYP11A1 or P450scc) acts on the cholesterol. 
   * **Cholesterol desmolase** catalyzes the conversion of **cholesterol** into **pregnenolone**, which is the first committed step and universal precursor for all steroid hormones.

> [!warning] Diagram Alert
> Flowchart showing ACTH binding to receptor -> cAMP production -> PKA activation -> activation of StAR protein -> transport of cholesterol into mitochondria -> conversion to pregnenolone by cholesterol desmolase

### **Clinical Significance: StAR Protein Deficiency**
Mutations or severe deficiencies in the gene encoding the **StAR protein** lead to a severe, often fatal pediatric condition known as **Lipoid Congenital Adrenal Hyperplasia (Lipoid CAH)** *(external knowledge)*.

* **Pathophysiology:** Without StAR, **cholesterol** cannot enter the mitochondria efficiently. It accumulates massively in the cytoplasm, leading to lipid-engorged (lipoid) adrenal glands that undergo cellular toxicity and death.
* **Hormonal Deficiencies:**
   * **Lack of [[mineralocorticoids]]** (e.g., **aldosterone**): Leads to severe salt-wasting, **[[hyponatremia]]**, **[[hyperkalemia]]**, and potentially fatal **hypovolemia**.
   * **Lack of [[glucocorticoids]]** (e.g., **cortisol**): Leads to fasting **[[Hypoglycemia in neonate|hypoglycemia]]**, shock, and a complete inability to mount a physiologic stress response.
   * **Lack of sex steroids** (e.g., **[[testosterone]]**): Leads to phenotypic feminization of genetically male (46, XY) infants due to absent fetal **[[androgens]]**.

### **Enzyme vs. Transporter Summary**

| Protein / Enzyme | Function in Steroidogenesis | Consequence of Deficiency |
| :--- | :--- | :--- |
| **StAR protein** | Transports **cholesterol** into the inner mitochondria | **Lipoid Congenital Adrenal Hyperplasia**; toxic accumulation of cellular lipids; loss of all steroid classes *(external knowledge)*. |
| **Cholesterol desmolase** | Converts **cholesterol** to **pregnenolone** | Complete block of steroid synthesis; functionally produces a very similar clinical presentation to StAR deficiency. |

### **Mnemonic**
To remember the primary function of the StAR protein:
**"StAR gets cholesterol to the STARt line!"**
*(StAR transports cholesterol into the inner mitochondrial membrane, which serves as the "start line" for the **cholesterol desmolase** enzyme to begin steroid synthesis).*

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
