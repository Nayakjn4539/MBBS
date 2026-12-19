---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 732
---


# Renal Cell Carcinoma (RCC)

Renal cell carcinoma (RCC) is the most common primary malignant tumor of the kidney in adults, accounting for 80-90% of all renal cancers. It typically arises from the renal tubular epithelium.

### Aetiology and Risk Factors
*   **Smoking:** The most significant acquired risk factor.
*   **Obesity and Hypertension:** Strongly correlated with an increased risk.
*   **Occupational exposure:** Exposure to [[cadmium]], asbestos, and petroleum products.
*   **Acquired cystic kidney disease:** Seen in patients undergoing long-term chronic dialysis.
*   **Genetic predisposition:** Majority are sporadic, but familial forms exist, most notably [[von Hippel-Lindau syndrome]] (VHL).

> [!warning] Diagram Alert
> Illustration showing the anatomical origin of various Renal Cell Carcinoma subtypes from different segments of the nephron

---

### Classification and Clinicopathological Features

The [[World Health Organization#World Health Organization|World Health Organization]] (WHO) classifies RCC into several distinct variants based on [[Investigations to diagnose Ectopic Pregnancy#Genetics|genetics]], morphology, and origin.

| Feature | Clear-cell RCC | Papillary RCC | Chromophobe RCC | Collecting duct carcinoma |
| :--- | :--- | :--- | :--- | :--- |
| **Incidence** | 70-80% (Most common) | 10-15% | 5-8% | ~1% |
| **Cell of Origin** | [[Proximal convoluted tubule]] (PCT) | [[Distal convoluted tubule]] (DCT) | [[Intercalated cells]] of collecting ducts | Medullary collecting ducts (Bellini ducts) |
| **Genetics** | Loss of material on short arm of chromosome 3 (3p); loss of VHL gene. | Trisomy 7, Trisomy 17, loss of Y; MET proto-oncogene mutation. | Multiple chromosome losses, hypodiploidy; associated with Birt-Hogg-DubÃ© syndrome. | Not well-defined. |
| **Gross Appearance** | Solitary, unilateral, bright yellow to grey-white with prominent cystic change, [[Tissue Necrosis\|necrosis]], and [[haemorrhage]]. | Multifocal, bilateral, less yellow (lower lipid content), haemorrhagic, and cystic. | Tan-brown, uniform, solid. | Grey-white, irregular, highly infiltrative into the medullary region. |
| **Microscopy** | Solid to tubular growth pattern; polygonal cells with clear cytoplasm (due to [[glycogen]] and [[Lipids\|lipid]]); delicate branching vasculature (chicken-wire). | Papillae lined by cuboidal/low columnar cells; fibrovascular cores containing foamy histiocytes; psammoma bodies present. | Solid sheets of pale clear cells with well-defined cytoplasmic margins, perinuclear halo, and granular cells; plant-like cells. | Irregular channels lined by malignant cells with a hobnail appearance; prominent desmoplasia (fibrotic stroma). |
| **Stains** | PAS positive, Oil Red O positive | - | Hale's colloidal iron stain positive | - |
| **Prognosis** | Aggressive | Better than clear cell | Excellent (Best prognosis) | Extremely poor (Worst prognosis) |

*Note: Another rare pediatric variant is the **Xp11 translocation carcinoma**, which presents with clear cytoplasm and papillary architecture.*

---

### Clinical Features

The clinical presentation of Renal Cell Carcinoma is highly variable, earning it the moniker "the great mimic" due to its myriad of systemic manifestations. 

#### 1. The Classic Triad
Seen in only 10% of patients, usually indicating advanced disease:
*   **Painless intermittent gross [[haematuria]]**: The most common and reliable presenting feature (seen in over 60% of cases).
*   **Flank pain / Costovertebral pain**: Due to stretching of the renal capsule or invasion.
*   **Palpable abdominal mass**.

> **Mnemonic for Classic Triad:** 
> **H**ard **P**alpable **M**ass 
> **H**aematuria
> **P**ain (flank)
> **M**ass (abdominal)

#### 2. Paraneoplastic Syndromes
RCC is notorious for producing ectopic hormones and cytokines, leading to diverse [[Hepatocellular Carcinoma#Paraneoplastic Syndromes|paraneoplastic syndromes]]:
*   **Polycythaemia**: Due to ectopic [[erythropoietin]] (EPO) production.
*   **Hypercalcaemia**: Due to [[parathyroid hormone-related peptide]] (PTHrP) secretion.
*   **[[Cardiovascular Diseases|Hypertension]]**: Due to excessive renin production.
*   **[[Cushing syndrome]]**: Due to ectopic [[Adrenocorticotropic Hormone|ACTH]] production.
*   **Stauffer syndrome**: Non-metastatic hepatic dysfunction associated with RCC.
*   **Feminization/Masculinization**: Due to gonadotropin secretion.

> **Mnemonic for RCC Paraneoplastic Syndromes:**
> **PEAR** 
> **P**THrP (Hypercalcaemia)
> **E**rythropoietin (Polycythaemia)
> **A**CTH (Cushing's)
> **R**enin (Hypertension)

#### 3. Left-Sided Varicocele
*   A classic clinical sign is the sudden development of a left-sided [[varicocele]] in older males.
*   **Mechanism**: The tumor invades the left renal vein, blocking the drainage of the left gonadal vein (which drains directly into the left renal vein, unlike the right gonadal vein which drains into the IVC).

---

### Spread and Metastasis

RCC has a highly predictable and unique pattern of spread:

1.  **Local / Direct Extension:**
    *   Penetrates the renal capsule to invade the perinephric fat, [[Adrenal Glands - Anatomy and Physiology|adrenal glands]], and surrounding tissues.
2.  **Haematogenous Spread:**
    *   Has a striking tendency to invade the renal vein. 
    *   It can grow as a solid column of tumor tissue up the inferior vena cava (IVC) and can even extend into the right atrium of the [[heart]], blocking venous return.
    *   Common distant metastatic sites include the [[Anantomical development of lungs|lungs]] (often presenting as "cannonball" metastases), bones (osteolytic lesions), liver, and brain.
3.  **Lymphatic Spread:**
    *   Involves the regional hilar lymph nodes and para-aortic lymph nodes.

> [!warning] Diagram Alert
> Flowchart illustrating the hematogenous spread of Renal Cell Carcinoma from the renal vein into the Inferior Vena Cava and right side of the heart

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
