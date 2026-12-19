---
status: pending
tags: []
subject: Biochemistry
topic: Inherited Metabolic Disorders
up: 540
---
# Methods of Newborn Screening

### Criteria for [[Examination of the Newborn#Newborn Screening|Newborn Screening]]

Newborn screening aims at the earliest possible recognition of Inherited Metabolic Disorders to prevent severe consequences, such as profound mental retardation or death, by timely intervention. The inclusion of a disorder in a national screening program is based on the following established criteria:

*   The disorder is biochemically well identified.
*   The incidence in the population is known.
*   The disorder is associated with significant morbidity and mortality.
*   An effective treatment is available.
*   There is a known period before which clinical intervention significantly improves the outcome.
*   An ethical, safe, simple, and inexpensive screening test with high sensitivity and specificity is available.

**Mnemonic to remember screening criteria:** **SCREEN**
*   **S**imple and safe test available
*   **C**lear biochemical identity
*   **R**ecognizable incidence in population
*   **E**ffective treatment exists
*   **E**arly intervention improves outcome
*   **N**otable morbidity and mortality if untreated

---

### Specimen Collection and Timing

Proper sample collection is critical to avoid false-negative results, especially in conditions heavily dependent on dietary intake, such as [[Phenylketonuria]] (PKU). 

*   **Timing:** Screening is typically performed within the first week after birth. For PKU specifically, testing must be delayed until the newborn has been exposed to 24–48 hours of protein feeding. Blood [[phenylalanine]] levels may be normal at birth because the maternal circulation clears excess amino acids through the placenta.
*   **Technique:** Blood is obtained via a heel-stick procedure.
*   **Storage:** The blood is applied to a filter paper (often called a Guthrie card) to form four to six circles (approximately 1 cm in diameter) and allowed to air-dry. 

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step process of newborn heel-stick blood collection onto filter paper, air drying, and transport to the screening laboratory.

---

### Core Methods of Newborn Screening

#### 1. Tandem Mass Spectrometry (MS-MS)
Tandem Mass Spectrometry represents a major technological breakthrough and is currently the method of choice in developed countries. It allows for the simultaneous analysis of over 40 analytes in a single blood specimen within a few minutes.

*   **Procedure:** 
    1. Small circles of the blood-soaked filter paper are punched out.
    2. Metabolites are extracted using organic solvents.
    3. Samples are chemically derivatized (usually by the formation of butyl esters).
    4. The derivatized sample is injected into the MS-MS for rapid analysis.
*   **Primary Targets:** The MS-MS screening programs predominantly focus on three groups of metabolites:
    *   [[Amino acids]] (detecting aminoacidemias)
    *   Fatty acid oxidation intermediates (detecting defects in [[beta-oxidation]])
    *   Short-chain organic acids (detecting [[Organic Aciduria#Organic Acidurias|organic acidurias]])
*   **Advantages:** Enormously enhanced predictive efficiency, high sensitivity, and high specificity compared to older bacterial inhibition methods.

#### 2. Bacterial Inhibition Assay (Guthrie Test)
The Guthrie test was the first large-scale genetic screening initiative to be widely adopted, specifically designed for Phenylketonuria (PKU).

*   **Principle:** It is a rapid biological screening test utilizing specific strains of the bacteria *Bacillus subtilis*.
*   **Mechanism:** *Bacillus subtilis* requires phenylalanine as an essential growth factor and cannot grow in a medium devoid of it. When the patient's blood sample is placed on the medium, the extent of bacterial growth is directly proportional to the phenylalanine concentration in the blood.
*   **Current Status:** While historically significant, the Guthrie test has largely been superseded by more precise and quantitative methods, such as fluorometric assay and Tandem Mass Spectrometry.

#### 3. Fluorometric and Other Biochemical Assays
*   Modern screening often uses fluorometric assay methods for specific enzymes or metabolites where MS-MS is not the primary tool, providing excellent accuracy and a low false-positive rate.
*   Specific biochemical spot tests, such as checking for reducing substances in the urine (using Benedict's test) combined with a negative glucose oxidase test, can be used clinically to screen for [[Galactosemia]].

---

### Key Inherited Metabolic Disorders Detected via Screening

| Category | Disorders Screened | Primary Metabolite/Marker Detected |
| :--- | :--- | :--- |
| **Amino Acid Disorders** | Phenylketonuria (PKU) | Elevated Phenylalanine |
| | [[Maple Syrup Urine Disease]] (MSUD) | Elevated [[Leucine]], [[Isoleucine]], [[Valine]] |
| | [[One-Carbon Metabolism\|Homocystinuria]] | Elevated [[Methionine]] and Homocysteine |
| | [[Tyrosinemia type 1\|Tyrosinemia]] | Elevated [[Tyrosine]] |
| **Organic Acidurias** | Propionic acidemia, Methylmalonic aciduria | Specific short-chain organic acids |
| **Fatty Acid Oxidation Defects** | Medium-chain acyl-CoA dehydrogenase deficiency (MCAD) | Specific acylcarnitines (C8-C10) |
| **Carbohydrate Disorders** | Galactosemia | Elevated [[Galactose]] / Deficient Galactose-1-phosphate uridyltransferase |
| **Endocrine/Other** | [[Congenital hypothyroidism]] (CH) | Elevated TSH / Low T4 |
| | [[Congenital adrenal hyperplasia]] (CAH) | Elevated 17-hydroxyprogesterone |
| | [[Glucose-6-phosphate dehydrogenase deficiency]] | Decreased [[Glucose-6-phosphate dehydrogenase\|G6PD]] enzyme activity |
| | Biotinidase deficiency | Decreased biotinidase activity |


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
