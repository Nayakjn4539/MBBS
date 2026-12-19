---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 156
---

# Glucose

### Glucose ([[Glucose|Dextrose]])

Glucose is a monosaccharide and the most abundant organic molecule in nature. It is an aldohexose (containing an aldehyde functional group and six carbon atoms) with the molecular formula $C_6H_{12}O_6$. Because naturally occurring glucose rotates plane-polarized light to the right (dextrorotatory), it is commonly referred to in clinical practice as Dextrose.

#### Biomedical Importance and Physiologic Role
Glucose occupies the central position in human [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]] and serves as the primary and universal fuel for the body. 
*   **Preferred Energy Source:** It is the primary metabolic fuel for mammals and the universal fuel for the fetus.
*   **Obligatory Fuel:** Certain tissues and organs rely exclusively or predominantly on glucose for their energy requirements. These include the brain, renal medulla, [[cornea]], [[retina]], testes, and [[Red Cells|erythrocytes]] (RBCs). 
*   *Note:* Mature erythrocytes lack mitochondria and are entirely dependent on anaerobic [[glycolysis]] for energy, making glucose their only metabolic fuel in both fed and fasting states.
*   **Normal Blood Levels:** The normal fasting blood glucose level is tightly regulated between 70 to 110 mg/dL (3.9 to 6.1 mmol/L). 

#### Structural Representations
Glucose exists in both open-chain and cyclic forms, with the cyclic form being thermodynamically favored in aqueous solutions. 
*   **Fischer projection:** Represents the straight-chain, acyclic aldehyde form. 
*   **Haworth projection:** Represents the cyclic hemiacetal ring structure. Because the ring contains five carbons and one oxygen, it is called a pyranose ring (glucopyranose).
*   **Chair Conformation:** The actual 3D spatial arrangement of the pyranose ring, which is the most stable and thermodynamically favored conformation.

> [!warning] Diagram Alert
> structural representations of glucose showing the fischer projection straight chain and the haworth projection pyranose ring

#### Isomerism of Glucose
Glucose exhibits several types of stereoisomerism, which are biochemically highly significant:

**1. Enantiomers (D- and L- Isomerism)**
*   Determined by the orientation of the -OH group on the penultimate carbon (C-5). 
*   **D-Glucose** is the naturally occurring isomer. The human body contains enzymes that can only metabolize the D-isomer.

**2. Epimers**
Epimers are stereoisomers that differ in the configuration of the -OH group around a *single* specific asymmetric carbon atom (other than the anomeric carbon).
| Reference Sugar | Epimeric Carbon | Resulting Epimer |
| :--- | :--- | :--- |
| **Glucose** | C-2 | **[[Mannose]]** |
| **Glucose** | C-4 | **[[Galactose]]** |

*Mnemonic:* **G**alactose is at C-**4**, **M**annose is at C-**2**. Just remember: "**G**et **4** Apples, **M**an needs **2**".

**3. Anomers and Mutarotation**
When glucose undergoes cyclization, the carbonyl carbon (C-1) becomes a new chiral center known as the anomeric carbon.
*   This creates two anomers: **$\alpha$-D-glucose** (OH group points down) and **$\beta$-D-glucose** (OH group points up).
*   **[[Stereoisomers of Carbohydrates#Mutarotation|Mutarotation]]:** When dissolved in water, the $\alpha$ and $\beta$ anomers spontaneously interconvert through the open-chain form until an equilibrium mixture is reached. The equilibrium mixture consists of ~63% $\beta$-D-glucose, ~36% $\alpha$-D-glucose, and trace amounts of the acyclic form.

#### Clinical Significance and Pathologies

**1. [[Diabetes Mellitus]] and Hyperglycemia**
*   A metabolic disorder characterized by elevated fasting blood glucose (hyperglycemia) due to a relative or absolute deficiency of [[insulin]].
*   When blood glucose exceeds the renal threshold (~180 mg/dL), it spills into the urine, a condition termed **[[glycosuria]]**.
*   High concentrations of glucose cause osmotic diuresis (dehydration) and tissue damage.

**2. [[Glycated Hemoglobin]] (HbA1c)**
*   Blood glucose reacts spontaneously and non-enzymatically with the N-terminal valine of the $\beta$-chains of [[hemoglobin]] to form a ketoamine.
*   This process is called **glycation**.
*   Because the lifespan of an RBC is roughly 120 days, the level of HbA1c reflects the average blood glucose concentration over the preceding 2 to 3 months, making it a critical biomarker for long-term diabetes management. 

**3. Advanced Glycation End-products (AGEs)**
*   Chronic hyperglycemia leads to further complex rearrangements of glycated proteins, forming AGEs.
*   These AGEs cross-link essential proteins like [[Alveolar-Capillary Membrane|collagen]], resulting in stiffened connective tissues, hardened blood vessels, and microvascular damage (contributing to diabetic nephropathy, retinopathy, and neuropathy).

**4. [[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]]**
*   A dangerous drop in blood glucose levels. Since the brain heavily relies on glucose, profound hypoglycemia can lead to confusion, lethargy, seizures, coma, permanent brain damage, and death.

#### Laboratory Tests for Glucose Detection

| Test Name | Principle | Diagnostic Utility / Observation |
| :--- | :--- | :--- |
| **Benedict's Test** | Glucose acts as a **reducing sugar**. In a mild alkaline solution, the free aldehyde group forms an enediol that reduces cupric ions ($Cu^{2+}$) to cuprous oxide ($Cu^+$). | Non-specific test for reducing sugars in urine. Yields a color change (green, yellow, orange, or brick-red precipitate) depending on concentration. |
| **Glucose Oxidase Test** | Enzymatic oxidation of exclusively $\beta$-D-glucose to gluconic acid and hydrogen peroxide ($H_2O_2$). A peroxidase then uses $H_2O_2$ to oxidize a dye to a colored product. | Highly specific for glucose. Used universally in clinical labs and home glucometer test strips. |
| **Osazone Test** | Reaction of reducing sugars with phenylhydrazine at boiling temperatures. | D-glucose forms characteristic needle-shaped or broomstick-shaped glucosazone crystals. |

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
