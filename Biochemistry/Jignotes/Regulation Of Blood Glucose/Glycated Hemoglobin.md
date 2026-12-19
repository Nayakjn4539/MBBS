---
status: pending
tags: []
subject: Biochemistry
topic: Regulation Of Blood Glucose
up: 349
---

# Glycated Hemoglobin

### Glycated Hemoglobin (HbA1c)

**Glycated hemoglobin** (also known as **HbA1c**, **glycohemoglobin**, or **A1C**) is a modified form of adult hemoglobin A (HbA) resulting from the non-enzymatic attachment of a sugar residue to the amino acids of the protein. It serves as a vital biochemical marker for the long-term assessment of **[[blood glucose homeostasis]]** in patients with **[[diabetes mellitus]]**.

> [!warning] Diagram Alert
> Schematic representation of red blood cells exposed to varying concentrations of blood glucose over their 120-day lifespan, leading to the proportional formation of HbA1c.

---

#### Biochemical Mechanism of Formation

The formation of HbA1c is a continuous, non-enzymatic process directly proportional to the concentration of glucose in the blood. It occurs through a sequence of reactions known collectively as the **Maillard reaction**:

1.  **Schiff Base Formation:** The aldehyde group of acyclic [[glucose]] reacts spontaneously and non-enzymatically with the free amino group of the **N-terminal valine** residue of the **beta-globin chains** of [[hemoglobin]]. This forms a highly reversible and unstable aldimine linkage (Schiff base).
2.  **Amadori Rearrangement:** The unstable Schiff base undergoes a spontaneous internal structural rearrangement to form a highly stable, irreversible **ketoamine** (1-deoxyfructose derivative). 

*Mnemonic for Glycation Steps:* **S.A.M.** 
*   **S**chiff base formation
*   **A**madori rearrangement
*   **M**aillard reaction (the overall pathway)

> [!warning] Diagram Alert
> Chemical reaction flowchart showing Glucose + Hemoglobin -> Schiff Base -> Amadori Rearrangement -> stable Ketoamine (HbA1c).

---

#### Fractions of Glycated Hemoglobin

While HbA1c is the most clinically relevant, several minor glycated fractions (collectively termed **HbA1** or fast-moving hemoglobins) exist depending on the carbohydrate attached:

| Glycohemoglobin Fraction | Attached Carbohydrate / Metabolite |
| :--- | :--- |
| **HbA1a1** | Fructose 1,6-bisphosphate attached to N-terminal of $\beta$ chain |
| **HbA1a2** | Glucose 6-phosphate attached to N-terminal of $\beta$ chain |
| **HbA1b** | Pyruvic acid attached to N-terminal of $\beta$ chain |
| **HbA1c** | Glucose attached to N-terminal Valine of $\beta$ chain (accounts for ~80% of all glycated Hb) |

---

#### Clinical Significance and Biomedical Importance

**1. Index of Long-Term Glycemic Control**
Because human **[[Red Cells\|erythrocytes]]** (RBCs) have an average lifespan of 120 days, the level of HbA1c reflects the integrated, average blood glucose concentration over the preceding 8 to 12 weeks (2-3 months). It provides a far more accurate representation of glycemic control than a single fasting or post-prandial glucose measurement.

**2. Prediction of Diabetic Complications**
Consistently elevated HbA1c levels strongly correlate with the development of chronic microvascular and macrovascular complications of diabetes mellitus, such as:
*   **[[Diabetic retinopathy]]**
*   **[[Diabetic nephropathy]]**
*   **Diabetic neuropathy**
*   **[[Atherosclerosis]]** and **coronary heart disease**

Persistent [[Diabetes Mellitus\|hyperglycemia]] leads to further degradation of these glycated proteins into **Advanced Glycation End-products (AGEs)**. AGEs cross-link structural proteins like [[Alveolar-Capillary Membrane|collagen]], causing basement membrane thickening, loss of vascular elasticity, and activation of inflammatory cytokines via specific cell surface receptors (**RAGE**).

---

#### Diagnostic Criteria and Reference Ranges

The concentration of HbA1c is expressed as a percentage of the total hemoglobin concentration.

| Clinical Status | HbA1c Level (%) | Corresponding Fasting Plasma Glucose |
| :--- | :--- | :--- |
| **Normal / Healthy** | < 5.6% | < 100 mg/dL (< 5.6 mmol/L) |
| **Pre-diabetes (Impaired Tolerance)** | 5.7% – 6.4% | 100 – 125 mg/dL |
| **Diabetes Mellitus** | $\ge$ 6.5% | $\ge$ 126 mg/dL ($\ge$ 7.0 mmol/L) |
| **Therapeutic Target for Diabetics** | < 7.0% | Varies (Individualized tightly controlled) |

*(Note: In poorly controlled diabetes, HbA1c levels can rise to as high as 15%.)*

---

#### Estimated Average Glucose (eAG)

The American Diabetes Association (ADA) utilizes a mathematical formula to translate the HbA1c percentage into an **Estimated Average Glucose (eAG)**, which patients can easily correlate with their daily glucometer readings.

*   **Formula:** **eAG (mg/dL) = (28.7 × HbA1c) – 46.7**

*Examples:*
*   HbA1c of 6% $\approx$ 126 mg/dL
*   HbA1c of 8% $\approx$ 183 mg/dL
*   HbA1c of 10% $\approx$ 240 mg/dL

---

#### Laboratory Assay Methods

The measurement of HbA1c relies on the charge or structural differences between normal hemoglobin A and glycated variants. Common analytical techniques include:

1.  **High Performance Liquid Chromatography (HPLC):** Utilizes cation-exchange chromatography. Considered the gold standard. Glycated hemoglobins migrate faster than unglycated HbA, hence the term "fast hemoglobins".
2.  **Immunoassays:** Uses monoclonal antibodies targeting the glycated N-terminal residues.
3.  **Affinity Chromatography:** Specifically binds the cis-diol groups of the glucose moiety attached to hemoglobin, separating glycated from non-glycated hemoglobin regardless of variant forms.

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
