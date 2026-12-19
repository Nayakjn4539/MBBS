---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 616
---
# Alpha Fetoprotein

### Basic Overview of Alpha Fetoprotein (AFP)

Alpha Fetoprotein (AFP) is an important plasma protein normally found in high concentrations in fetal blood during mid-pregnancy. It functions as the major serum protein in the developing human fetus, serving a role analogous to [[Albumin|serum albumin]] in adults. 

*   **Synthesis Site:** AFP is primarily synthesized by the embryonic yolk sac and the fetal liver.
*   **Postnatal Clearance:** Following birth, serum AFP levels decline rapidly to 1/100th of their peak fetal concentration. By one year of age, it decreases further, becoming almost negligible in normal adults. 

### Chemical Properties
*   **Composition:** AFP is a glycoprotein consisting of roughly 95% protein and 5% carbohydrate moiety.
*   **Molecular Weight:** Ranges between 61,000 to 70,000 Daltons.
*   **Structure:** It exists as a monomeric unit (single polypeptide chain) with interior regions that share significant structural homology with human serum albumin.
*   **Isoelectric Point:** Its isoelectric pH (pI) is approximately 4.8, physically and chemically resembling albumin.

### Normal Reference Values
Serum levels are measured utilizing immunoassay techniques.
*   **Healthy Adults (Males & Non-pregnant Females):** < 15 to 20 ng/mL.
*   **Infants (up to 1 year):** < 30 ng/mL.
*   **Gestation (Maternal Serum):** Normal is 15–40 μg/mL during gestation, dropping to < 1.0 μg/mL at 40 weeks.

---

### Clinical Significance of AFP

Alpha Fetoprotein serves as a highly valuable diagnostic marker in two primary medical scenarios: as a tumor marker in oncology and as a screening tool in maternal serum screening during obstetrics.

#### 1. AFP as a Tumor Marker (Oncology)
Hepatoma cells are biologically analogous to fetal hepatocytes and regain the capability to synthesize AFP. 
*   **Marked Elevations:** Drastic increases in serum AFP are the most specific and ideal indicator for [[hepatocellular carcinoma]] (primary liver cancer), germ cell tumors, and ovarian teratomas (teratoblastomas).
*   **Mild Elevations:** Mildly elevated AFP levels can help evaluate a hepatic mass and are suggestive of non-malignant liver pathologies like chronic hepatitis and [[Primary Biliary Cirrhosis|liver cirrhosis]].

#### 2. AFP in Maternal Serum Screening (Obstetrics)
Testing for AFP in maternal blood is a routine part of prenatal screening to assess fetal development and identify [[congenital anomalies]].

| Clinical Condition | AFP Level in Maternal Serum |
| :--- | :--- |
| **Open Neural Tube Defects** (e.g., [[Neural Tube defects\|Spina bifida]], [[Anencephaly]]) | Increased |
| **Multiple Fetuses** (Twins/Triplets) | Increased |
| **Fetal Distress** or **Fetal Death** | Increased |
| **[[Turner Syndrome]]** | Increased |
| **[[Down Syndrome]]** (Trisomy 21) | Decreased |

> [!warning] Diagram Alert
> A flowchart showing the differential diagnosis of abnormal maternal serum AFP levels, branching into high AFP (neural tube defects, multiple gestation, fetal death) and low AFP (Down syndrome)

---

### Mnemonic for Elevated AFP

To remember the common causes of elevated Alpha Fetoprotein in clinical scenarios, remember the word **HAFP** (High AFP):

*   **H** - **Hepatocellular carcinoma** / **Hepatitis**
*   **A** - **Anomalies** (Open [[neural tube defects]] like anencephaly)
*   **F** - **Fetal death** / **Fetal distress**
*   **P** - **Plural fetuses** (Multiple gestations)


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
