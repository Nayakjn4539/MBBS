---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 158
---

# Galactose

### Introduction and Chemical Nature
Galactose is a biologically significant aldohexose, meaning it is a six-carbon monosaccharide containing an aldehyde functional group. Its empirical formula is $C_6H_{12}O_6$. Although rarely found free in nature, it plays an indispensable role as a structural building block in human biochemistry and nutrition.

> [!warning] Diagram Alert
> chemical structure of galactose side by side with glucose highlighting the c4 position

### Structural Features & Isomerism
*   **Epimerism:** Galactose is the **C-4 epimer** of [[glucose]]. This means that the two sugars differ entirely only in the spatial orientation of the hydrogen (H) and hydroxyl (-OH) groups around the 4th carbon atom. 
*   **Isomerism:** It is also a structural isomer of [[fructose]] and [[mannose]].
*   **Anomerism:** Since it possesses a free anomeric carbon in its ring structure, it exists in both $\alpha$ and $\beta$ forms and exhibits [[Stereoisomers of Carbohydrates#Mutarotation|mutarotation]] in aqueous solutions.

> **Mnemonic:** To remember the epimer carbon number, think **"GAL-4-CTOSE"** (Galactose is the C-4 epimer of glucose). 

### Physical and Chemical Properties
*   **Reducing Property:** It possesses a free aldehyde group in its open-chain form, making it a reducing sugar. It yields a positive result in Benedict's test.
*   **Optical Activity:** It is naturally dextrorotatory (rotates plane-polarized light to the right).
*   **Solubility and Taste:** It is less soluble in water and less sweet compared to glucose.
*   **Oxidation:** When treated with strong oxidizing agents like hot nitric acid ($HNO_3$), galactose yields a dicarboxylic acid known as mucic acid. The characteristic insoluble crystals of mucic acid are highly specific and are used in the laboratory for the identification of galactose.
*   **Reduction:** The enzyme aldose reductase reduces galactose into its corresponding sugar alcohol, galactitol (also known as dulcitol).

### Sources and Biological Importance
*   **Dietary Source:** The major dietary source is [[lactose]] (milk sugar), which is a disaccharide comprised of $\beta$-D-galactose and $\beta$-D-glucose joined by a $\beta(1 \rightarrow 4)$ glycosidic linkage. It is hydrolyzed by the intestinal enzyme lactase.
*   **Endogenous Synthesis:** Humans can synthesize galactose internally from glucose within the mammary gland for the production of breast milk lactose.
*   **Structural Role:** It is a vital constituent of several complex macromolecules:
    *   **[[Glycolipids]]:** Forms a major part of [[galactocerebrosides]], which are heavily concentrated in the myelin sheath of nerve tissue.
    *   **[[Glycosaminoglycans]] (GAGs):** It is a structural component of certain GAGs like [[keratan sulfate]] (which lacks uronic acid and instead uses galactose).
    *   **[[Glycoproteins]] & [[Gangliosides]]:** Critical for cellular intercommunication, receptor functions, and [[ABO Blood Group System|ABO blood group antigens]].

### Metabolism of Galactose
Absorbed dietary galactose travels via the portal circulation to the liver, where it is rapidly converted into glucose for energy utilization. 

> [!warning] Diagram Alert
> metabolic pathway of galactose conversion to glucose showing galactokinase galt and epimerase steps

The metabolism involves three major enzymatic steps:
1.  **Phosphorylation:** Galactose is phosphorylated to galactose 1-phosphate by the enzyme galactokinase, utilizing ATP as the phosphate donor. 
2.  **Uridyl Transfer:** Galactose 1-phosphate reacts with [[Glycogenesis 1|UDP-glucose]] to form [[Fructose and Galactose Metabolism|UDP-galactose]] and glucose 1-phosphate. This displacement reaction is catalyzed by galactose 1-phosphate uridyl transferase (GALT).
3.  **Epimerization:** UDP-galactose is converted back to UDP-glucose by the enzyme UDP-hexose 4-epimerase, which can then re-enter the cycle or participate in [[glycogenesis]].

### Clinical Significance: Galactosemia
[[Galactosemia]] is an inherited autosomal recessive disorder characterized by the inability to properly metabolize galactose. This leads to toxic accumulations of galactose and its derivatives in tissues.

#### Comparison of Galactosemia Types
| Feature | [[Classic Galactosemia]] | Galactokinase Deficiency |
| :--- | :--- | :--- |
| **Defective Enzyme** | Galactose 1-phosphate uridyl transferase (GALT) | Galactokinase |
| **Accumulating Substance** | Galactose 1-phosphate and galactitol | Galactose and galactitol |
| **Clinical Severity** | Severe | Mild, mostly benign |
| **Hepatic Involvement** | Hepatomegaly, [[jaundice]], [[Primary Biliary Cirrhosis\|liver cirrhosis]] | Absent |
| **Neurological Involvement** | Severe mental retardation, lethargy | Absent |
| **Ocular Involvement** | Early-onset cataracts (due to galactitol osmotic damage) | Early-onset cataracts |
| **Infection Risk** | High risk for *E. coli neonatal sepsis* | Normal risk |

> **Mnemonic:** For Classic Galactosemia symptoms, remember **FAIL**:
> **F**ailure to thrive / Feeding difficulties
> **A**bnormal liver (hepatomegaly & jaundice)
> **I**ntellectual disability (mental retardation)
> **L**ens opacity (cataracts)

#### Laboratory Diagnosis of Galactosemia
*   **Urine Testing:** Positive for reducing sugars (Benedict's test is positive).
*   **Specific Glucose Test:** Negative for glucose (Glucose oxidase test is negative), differentiating it from [[diabetes mellitus]].
*   **Confirmatory Test:** Direct enzyme assay using erythrocytes establishing the absence of the GALT enzyme.

#### Management
*   Immediate and strict removal of all galactose and lactose from the diet (stopping breastfeeding and dairy products) up to 4-5 years of age.
*   Even with adequate treatment, females are at high risk for premature ovarian failure.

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
