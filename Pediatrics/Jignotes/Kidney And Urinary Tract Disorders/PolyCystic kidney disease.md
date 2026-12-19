---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 382
Date: 2026-11-06
Time: 07:49
video link:
---
# PolyCystic kidney disease

Polycystic kidney disease is an inherited cystic kidney disease characterized by the formation of multiple cysts within the renal parenchyma, leading to progressive kidney enlargement and functional impairment. It is broadly classified into two distinct forms based on the pattern of inheritance: [[Autosomal recessive polycystic kidney disease]] (ARPKD) and [[Autosomal dominant polycystic kidney disease]] (ADPKD).

---

### Autosomal Recessive Polycystic Kidney Disease (ARPKD)

#### Genetics and Pathogenesis
*   **Inheritance:** Autosomal recessive.
*   **Gene Defect:** Mutations in the *PKHD1* gene.
*   **Protein Defect:** Encodes for the protein fibrocystin (also known as polyductin).
*   **Pathology:** Causes ectasia (dilation) of the renal collecting tubules, which are arranged radially from the renal cortex to the renal medulla. It is virtually always associated with congenital hepatic fibrosis.

#### Clinical Manifestations
*   **Neonatal Presentation:** 
    *   Often detected on antenatal ultrasound.
    *   Presents with oliguria and bilaterally enlarged, palpable kidneys.
    *   Severe cases present with respiratory insufficiency due to pulmonary hypoplasia (secondary to fetal [[oligohydramnios]]/Potter's syndrome).
*   **Childhood Presentation:** 
    *   [[Cardiovascular Diseases|Hypertension]].
    *   Renal insufficiency.
    *   Enlarged kidneys.
    *   Features of [[portal hypertension]] (due to associated congenital hepatic fibrosis).

#### Diagnosis and Imaging
*   **Ultrasonography (USG):** Shows bilaterally enlarged, diffusely echogenic kidneys ("bright kidneys") with loss of corticomedullary differentiation. High-resolution ultrasound may reveal small elliptical cysts oriented perpendicular to the cortex.
*   **Liver USG:** Reveals periportal echogenicity, intrahepatic bile duct dilatation, Caroli disease, or hepatic cysts.
*   **Computed Tomography (CT):** Contrast-enhanced CT shows a characteristic striate pattern of contrast excretion on delayed films.

#### Prognosis
*   Significant risk of rapid progression; stage IV chronic kidney disease affects over 50% of patients by the age of 10 years.

---

### Autosomal Dominant Polycystic Kidney Disease (ADPKD)

#### Genetics and Pathogenesis
*   **Inheritance:** Autosomal dominant.
*   **Gene Defect:** Mutations in *PKD1* (located on chromosome 16, responsible for most cases) or *PKD2* (located on chromosome 4).
*   **Protein Defect:** Encodes for polycystin 1 and polycystin 2, respectively. These membrane proteins regulate tubular and vascular development. 

#### Clinical Manifestations
*   **General Course:** Typically presents beyond the third decade of life, but can be detected in childhood.
*   **Renal Features in Childhood/Adolescence:**
    *   Episodic frank hematuria or microscopic hematuria.
    *   Hypertension.
    *   Recurrent urinary tract infection (UTI).
    *   Palpable kidneys.
    *   Gradual decline in [[Renal Function Tests|renal function]].
*   **Extrarenal Manifestations:**
    *   Cysts in the liver, [[spleen]], and [[pancreas]].
    *   Cardiac anomalies, particularly [[mitral valve prolapse]].
    *   Vascular anomalies, such as fusiform berry aneurysms of the cerebral arteries.

#### Diagnosis and Imaging
*   **Ultrasonography (USG):** Demonstrates multiple irregular, rounded cysts of varying sizes disrupting the normal architecture in both kidneys.
*   **Family Screening:** USG screening of parents or grandparents is usually positive (unless the mutation is *de novo*).

#### Management
*   **Blood Pressure Control:** Angiotensin-converting enzyme inhibitors (ACE inhibitors) are the mainstay of treatment to control hypertension and limit glomerular hyperfiltration and [[proteinuria]].
*   **Investigational Therapies:** Drugs targeting disease progression include inhibitors of the mTOR pathway (e.g., [[sirolimus]], [[everolimus]]) and V2 receptor antagonists (e.g., tolvaptan).

---
### Comparison of ARPKD and ADPKD

| Feature | ARPKD | ADPKD |
| :--- | :--- | :--- |
| **Inheritance** | Autosomal recessive | Autosomal dominant |
| **Mutated Gene** | *PKHD1* | *PKD1* (chromosome 16), *PKD2* (chromosome 4) |
| **Defective Protein** | Fibrocystin | Polycystin 1, Polycystin 2 |
| **Age of Onset** | Fetal, neonatal, or early childhood | Usually adulthood, occasionally childhood |
| **Renal Ultrasound** | Enlarged, diffusely echogenic kidneys with tiny radial cysts | Multiple macroscopic, irregular cysts of varying size |
| **Key Extrarenal Features**| Congenital hepatic fibrosis, pulmonary hypoplasia | Berry aneurysms, mitral valve prolapse, cysts in liver/spleen/pancreas |

> [!warning] Diagram Alert
> flowchart comparing the genetic, clinical, and radiological features of ARPKD and ADPKD

---

### Mnemonics

**Mnemonic for extrarenal features of ADPKD: "MAD Cysts"**
*   **M**itral valve prolapse
*   **A**neurysms (fusiform berry aneurysms in the brain)
*   **D**ominant inheritance
*   **Cysts** (found in the liver, spleen, and pancreas)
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
