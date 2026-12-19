---
status: pending
tags: []
subject: Biochemistry
topic: Body Fluids
up: 644
---

# Amniotic Fluid

Amniotic fluid is a specialized biological liquid produced by the fetal membranes and the [[Human Chorionic Gonadotropin|fetus]]. It surrounds the developing fetus throughout pregnancy and undergoes significant dynamic changes in volume and biochemical composition as the gestation progresses. It is typically a clear liquid containing desquamated fetal cells and trace amounts of [[lipids]].

#### Volume Dynamics
The volume of amniotic fluid increases proportionally with the gestational age:
*   **2 weeks of gestation:** ~30 mL
*   **20 weeks of gestation:** ~350 mL
*   **At term:** 500–1000 mL

#### Functions of Amniotic Fluid
1.  **Physical Protection:** Acts as a shock absorber and provides a fluid cushion that physically protects the fetus from mechanical trauma.
2.  **Chemical Exchange:** Serves as a medium for the exchange of various biochemicals, metabolic waste, and nutrients between the maternal circulation and the fetus.

> [!warning] Diagram Alert
> visual representation of the fetus within the amniotic sac highlighting the pathways of fluid and solute exchange

---

### Biochemical Composition of Amniotic Fluid
The concentration of biochemical markers and cellular components shifts drastically as the fetus matures. 

| Parameter | Early Gestation | Pre-term |
| :--- | :--- | :--- |
| **Volume** | 450–1200 mL | 500–1400 mL |
| **Bilirubin** | < 0.075 mg/dL | < 0.025 mg/dL |
| **Creatinine** | 0.8–1.1 mg/dL | 1.8–4.0 mg/dL |
| **Estriol** | 10 µg/dL | > 60 µg/dL |
| **Lecithin-Sphingomyelin (L/S) ratio** | < 1:1 | > 2:1 |

---

### Diagnostic Importance: Amniocentesis
[[Amniotic Fluid|Amniocentesis]] is the clinical procedure used to collect amniotic fluid for analysis. It is highly valuable in [[Anencephaly#Prenatal Diagnosis|prenatal diagnosis]] for assessing fetal well-being, maturity, and detecting genetic or metabolic anomalies. 

#### 1. Assessment of Fetal Maturity
*   **[[Kidney function tests|Creatinine]] Concentration:** Used as an indicator of fetal renal maturity and muscle mass. A creatinine concentration of **> 1.6 mg/dL** reliably indicates fetal maturity.
*   **Cytological Staining:** Staining of [[Adipocyte Differentiation|fat cells]] present in the fluid also helps estimate the maturity level of the fetus.

#### 2. Assessment of Fetal Lung Maturity
*   **Lecithin-sphingomyelin ratio (L/S ratio):** An index of the concentration of [[pulmonary surfactant]] (a surface-tension-lowering complex). 
*   In late pregnancy, fetal alveolar cells begin synthesizing large amounts of dipalmitoyl-lecithin, while [[sphingomyelin]] levels remain relatively constant.
*   **Interpretation:**
    *   **L/S Ratio $\ge$ 2:1**: Indicates adequate [[Acute Respiratory Distress Syndrome|fetal lung maturity]].
    *   **L/S Ratio < 1.2:1**: Indicates severe immaturity and a high risk of [[respiratory distress syndrome]] (RDS). Induced delivery should be delayed if possible.

#### 3. Detection of Hemolytic Disease of the Newborn
*   Measurement of [[bilirubin]] levels in the amniotic fluid via direct spectrophotometry is essential for the early detection and management of [[hemolytic disease of the newborn]] (e.g., [[erythroblastosis fetalis]]). 

#### 4. Detection of Neural Tube Defects (NTDs)
*   **[[Alpha fetoprotein]] (AFP):** A major fetal serum protein. Elevated AFP levels in both the amniotic fluid and maternal serum strongly suggest open [[neural tube defects]]. (Normal amniotic AFP is 15–40 µg/mL during gestation and drops to < 1.0 µg/mL at 40 weeks).
*   *Other causes of elevated AFP:* Fetal distress, [[Turner syndrome]], and impending [[Congenital Toxoplasmosis|fetal death]].
*   **Acetylcholinesterase (AchE):** The fast-moving band of the cholinesterase isoenzyme is normally absent in amniotic fluid. Its presence is confirmatory for open neural tube defects when tested before 22–24 weeks of gestation.

#### 5. Diagnosis of Congenital and Metabolic Disorders
Analysis of cultured amniotic fluid cells or the fluid itself can detect:
*   **Chromosomal disorders:** e.g., [[Down Syndrome|Down's syndrome]] (via fetal karyotyping).
*   **Metabolic disorders:** e.g., [[Cystic fibrosis]].
*   **Inborn errors of metabolism:** Detection of specific abnormal metabolites, such as [[phenylalanine]] (for [[Phenylketonuria|phenylketonuria]]) and methylmalonic acid (for methylmalonic acidemia).
*   **Enzyme defects:** e.g., [[Tay-Sachs disease]] and other [[lysosomal storage diseases]].
*   **Sex-linked disorders:** e.g., [[Hemophilia]].

> [!warning] Diagram Alert
> flowchart showing the clinical applications of amniocentesis and the specific biochemical markers measured for various fetal conditions

---

### Mnemonic for Amniocentesis Findings
To remember the four major parameters evaluated in amniotic fluid, remember the acronym **C-A-L-B**:
*   **C** = **Creatinine** (General Fetal Maturity)
*   **A** = **Alpha fetoprotein** (Neural tube defects)
*   **L** = **Lecithin-sphingomyelin ratio** (Fetal lung maturity)
*   **B** = **Bilirubin** (Hemolytic disease of the newborn)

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
