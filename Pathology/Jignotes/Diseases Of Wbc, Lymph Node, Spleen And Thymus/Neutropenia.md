---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 438
---

# Neutropenia

### Definition and Grading
Neutropenia is defined as a reduction in the absolute neutrophil count (ANC) in the [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]]. The ANC is calculated by multiplying the total leukocyte count by the percentage of segmented neutrophils and band forms. Generally, an ANC below 1500/μL or 2000/μL indicates neutropenia.

**Grading of Neutropenia:**
*   **Mild neutropenia:** 1000–2000/μL.
*   **Moderate neutropenia:** 500–1000/μL.
*   **Severe neutropenia:** < 500/μL.

[[Agranulocytosis]] implies a severe reduction or complete absence of granulocytes in the peripheral blood, often indicating an ANC of <500/μL, but practically referring to a count of <200/μL.

### Etiology
The causes of neutropenia can be broadly classified into two major categories: decreased production by the bone marrow and increased destruction or peripheral sequestration.

**Mnemonic to remember the causes of Neutropenia:** 
*Remember the word* **"CHAMP"**
*   **C** - **C**hemotherapy and Cytotoxic drugs
*   **H** - **H**ypersplenism
*   **A** - **A**utoimmune disorders / **A**plastic anemia
*   **M** - **M**arrow infiltration (Leukemias, Metastases)
*   **P** - **P**athogens (Infections)

| Broad Category | Specific Causes |
| :--- | :--- |
| **Decreased Marrow Production** | • **[[Aplastic anemia]]:** Presents with pancytopenia including neutropenia.<br>• **Bone marrow infiltration:** [[Leukemia\|Leukemias]], [[Lymphoma\|lymphomas]], myeloma, and metastatic carcinomas replacing normal hematopoietic stem cells.<br>• **Drug-induced:** Cytotoxic chemotherapy, [[alkylating agents]].<br>• **Infections:** Viral infections (e.g., [[HIV  AIDS\|HIV]], [[Epstein-Barr virus]]), [[tuberculosis]].<br>• **Nutritional:** [[Megaloblastic anemia]] (due to [[Vitamin B12 deficiency]] or [[Folic Acid\|folate deficiency]] causing ineffective granulopoiesis).<br>• **Genetic/Familial:** [[Cyclic neutropenia]] (associated with periodic fevers). |
| **Increased Peripheral Destruction / Sequestration** | • **Hypersplenism:** Splenic enlargement (e.g., from [[visceral leishmaniasis]]/[[Leishmaniasis\|Kala-azar]], [[portal hypertension]]) leads to excessive sequestration and destruction of [[Leukocyte Classification#Neutrophils\|neutrophils]].<br>• **Immunologically mediated:** [[Systemic lupus erythematosus]] (autoantibodies targeting neutrophils), idiosyncratic drug reactions.<br>• **Overwhelming infections:** Severe bacterial sepsis leading to increased consumption of neutrophils at the site of inflammation. |

> [!warning] Diagram Alert
> flowchart illustrating the pathogenesis of neutropenia distinguishing between decreased production in the bone marrow and increased peripheral destruction/sequestration

### Clinical Features
The clinical manifestations of neutropenia are directly related to the severity of the neutrophil deficit. Patients become highly susceptible to overwhelming and life-threatening infections when the ANC falls below 500/μL. 

*   **Infections:** Markedly increased susceptibility to bacterial infections and fungal infections. Common offending organisms include opportunists like *[[Pseudomonas Aeruginosa|Pseudomonas]]*, various fungi, and endogenous commensal flora.
*   **Common Sites of Infection:** Infections frequently localize to the [[oral cavity]], skin, [[Anantomical development of lungs|lungs]], kidneys, [[urinary bladder]], and colon. 
*   **Symptoms:** Patients typically present with fever, chills, and extreme malaise. 
*   **Specific Lesions:** Ulcerating lesions and necrotizing lesions of the gingiva, floor of the mouth, and [[pharynx]] (often termed "agranulocytic angina") can occur due to the lack of an adequate acute inflammatory response. 

### Laboratory Diagnosis

**1. Complete Blood Count (CBC) and Peripheral Smear**
*   **Total leukocyte count (TLC):** Reduced.
*   **Differential leukocyte count (DLC):** Absolute decrease in neutrophils (ANC < 1500 - 2000/μL).
*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral blood smear]]:** Evaluated to confirm the automated count, look for immature cells (e.g., myeloblasts in [[acute myeloid leukemia]]), or identify associated abnormalities like pancytopenia or atypical lymphocytes. 

**2. Bone Marrow Examination**
*   Performed to establish the underlying etiology of the neutropenia.
*   **Hypercellular marrow:** Seen if neutropenia is due to peripheral destruction or sequestration (compensatory myeloid hyperplasia). 
*   **Hypocellular marrow:** Seen in aplastic anemia characterized by a lack of hematopoietic precursors and replacement by [[Adipocyte Differentiation|fat cells]].
*   **Infiltrative marrow:** Indicates replacement of normal marrow spaces by abnormal cells, as seen in [[myelophthisic anemia]], leukemias, or storage disorders.
*   **Maturation arrest:** Seen in certain drug toxicities or myelodysplastic syndromes where myeloid cells fail to differentiate fully into mature neutrophils.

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
