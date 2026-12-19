---
status: pending
tags: []
subject: Physiology
topic: Urinary System
up: 300
---

### Functions of the [[Kidney]]

The Kidney plays a vital role in maintaining the homeostasis of the [[Extracellular fluid]] compartment and ensuring the body's internal milieu remains stable. Its functions are broadly classified into excretory and non-excretory (regulatory, endocrine, and metabolic) categories. 

> [!warning] Diagram Alert
> flowchart illustrating the excretory and non excretory functions of the kidney

#### Excretory Functions
The primary role of the Kidney is to clear the blood of unwanted waste materials and excrete them into the Urine. 

*   **Excretion of Metabolic Waste Products:** The kidneys filter and excrete various end-products of metabolism that would be toxic if allowed to accumulate. These include:
    *   **Urea**: Formed from the metabolism of [[Amino acids]].
    *   **[[Uric Acid Synthesis Inhibitors|Uric acid]]**: Formed from the breakdown of [[Nucleic acids]].
    *   **[[Kidney function tests|Creatinine]]**: Generated from muscle Creatine.
    *   **[[Bilirubin]] metabolites**: End products of [[Hemoglobin]] breakdown.
*   **Excretion of Foreign Chemicals:** The kidneys are responsible for the elimination of ingested toxins, Drugs, pesticides, and food additives.
*   **Urine Formation:** This is achieved through three integrated processes: Glomerular ultrafiltration, [[Tubular reabsorption]], and [[Tubular secretion]].

#### Non-Excretory Functions

##### 1. Homeostatic and Regulatory Functions
The kidneys are the principal organs for regulating the volume and composition of the internal environment.

*   **Regulation of Extracellular Fluid Volume (ECF):** By adjusting the excretion of [[Sodium]] and Water, the kidneys control ECF volume. This is highly influenced by hormones such as [[Aldosterone]], [[Antidiuretic hormone]] (ADH), [[Atrial natriuretic peptide]] (ANP), and [[Angiotensin|Angiotensin II]].
*   **Regulation of [[Blood Pressure]]:** The kidneys control long-term Blood pressure through the maintenance of ECF volume and the activation of the [[Renin-angiotensin-aldosterone system]].
*   **Regulation of Osmolality:** The kidneys maintain plasma osmolality within a narrow range by excreting either concentrated or dilute Urine, depending on the body's hydration status.
*   **Regulation of Electrolyte Balance:** The kidneys precisely regulate the blood concentrations of various key ions, including Sodium (Na+), [[Potassium]] (K+), [[Calcium]] (Ca2+), [[Magnesium]] (Mg2+), Chloride (Cl-), [[Bicarbonate Buffer|Bicarbonate]] (HCO3-), and [[Phosphate]] (HPO42-).
*   **Regulation of Acid-Base Balance:** Along with the lungs and buffer systems, the kidneys maintain blood pH. They achieve this by excreting non-volatile acids (e.g., Sulfuric acid and Phosphoric acid), secreting Hydrogen ions, and generating or reabsorbing Bicarbonate.

##### 2. Endocrine Functions
The kidneys act as a significant endocrine organ, synthesizing and secreting hormones and vasoactive substances directly into the bloodstream.

*   **Secretion of [[Erythropoietin]]:** In response to tissue hypoxia, interstitial cells in the Peritubular capillary bed secrete Erythropoietin. This hormone stimulates [[Erythropoiesis]] (production of [[Red Cells|Red blood cells]]) in the Bone marrow.
*   **Secretion of Renin:** The Juxtaglomerular cells secrete Renin, an enzyme that catalyzes the conversion of Angiotensinogen to Angiotensin I, ultimately activating the Renin-angiotensin-aldosterone system to regulate systemic Blood pressure.
*   **Production of [[1,25-Dihydroxycholecalciferol|Calcitriol]] (1,25-dihydroxycholecalciferol):** The kidneys convert 25-hydroxycholecalciferol into Calcitriol, the active form of Vitamin D3. This hormone is essential for normal Calcium absorption by the [[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal tract]] and proper bone mineralization.
*   **Secretion of Local Hormones (Autacoids):** The kidneys produce [[Prostaglandins]] (e.g., PGE2, PGI2), Thromboxane A2, and [[Kinins]] which serve as paracrine regulators of renal blood flow and Glomerular filtration rate.

##### 3. Metabolic Functions
*   **[[Gluconeogenesis]]:** During periods of prolonged fasting or starvation, the kidneys synthesize [[Glucose]] from non-carbohydrate precursors (like amino acids). The kidneys can produce almost 20% of the liver's glucose capacity, playing a crucial role in maintaining blood glucose levels.

---

### Mnemonic for Kidney Functions
To easily remember the core functions of the kidney, use the mnemonic **A WET BED**:

*   **A** - Acid-Base Balance
*   **W** - Water Removal (Volume regulation)
*   **E** - Erythropoiesis (Erythropoietin production)
*   **T** - Toxin Removal (Metabolic waste excretion)
*   **B** - Blood Pressure Control (Renin secretion)
*   **E** - Electrolyte Balance
*   **D** - Vitamin D3 Activation (Calcitriol production)

---

### Summary of Renal Endocrine Products
| Hormone/Enzyme | Source within Kidney | Primary Action |
| :--- | :--- | :--- |
| **Erythropoietin** | Interstitial cells of the Peritubular capillary bed | Stimulates Erythropoiesis in Bone marrow |
| **Renin** | Juxtaglomerular cells of afferent arterioles | Cleaves Angiotensinogen, triggering the Renin-angiotensin-aldosterone system |
| **Calcitriol** | Proximal tubular cells | Increases intestinal Calcium and Phosphate absorption |
| **Prostaglandins & Kinins** | Renal medullary interstitial cells, arterioles | Local vasodilation to maintain Renal blood flow |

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
