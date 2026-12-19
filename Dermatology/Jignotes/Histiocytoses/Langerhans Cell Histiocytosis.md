---
status: pending
tags: []
subject: Dermatology
topic: Histiocytoses
up: 307
---
# Langerhans Cell Histiocytosis (LCH)

## Overview & Pathogenesis
Langerhans cell histiocytosis (LCH) is a rare proliferative disorder of Langerhans cells, which are specialized antigen-presenting dendritic cells derived from the bone marrow. 
*   **Genetics:** Approximately 50% of patients possess a [[Malignant Melanoma|BRAF V600E mutation]]. Occasionally, LCH occurs concurrently with Erdheim-Chester disease (termed mixed histiocytosis), largely driven by this mutation. 
*   **Risk Factors:** Children conceived via in vitro fertilization (IVF) before the year 2002 appear to have an increased risk for developing LCH.
*   **Demographics:** Incidence in children is roughly 2.6 cases per 1 million. Boys are slightly more affected than girls. In adults, the disease has a higher propensity for mucocutaneous lesions, a higher reactivation rate (63% vs. 37% in children), and a higher overall mortality rate (24% vs. 11%). 

## Clinical Spectrum & Classification
The disease spans a broad spectrum of presentations based on the age of onset and extent of involvement. It is historically divided into four main variants.

| Disease Variant | Age of Onset | Clinical Course | Key Characteristics |
| :--- | :--- | :--- | :--- |
| **Letterer-Siwe disease** | < 2 years | Acute, disseminated | Rapidly progressive. Involves bone (80%), skin (50%), and [[Chronic Liver Disease\|hepatosplenomegaly]] (30%). Fatal if untreated. |
| **Hand-Schüller-Christian disease** | < 5 years | Chronic, progressive | Features a classic diagnostic triad (see mnemonic below). |
| **Eosinophilic Granuloma** | > 5 years | Benign, localized | Solitary or multiple osteolytic bone lesions (commonly temporoparietal region or ribs). Can erode through to the skin. |
| **Hashimoto-Pritzker disease** | Congenital / Birth | Self-healing | Congenital, self-healing reticulohistiocytosis. Typically presents with isolated skin lesions that spontaneously regress. |

**Mnemonic for Hand-Schüller-Christian Triad:** 
Remember **"CDE"** for the classic triad:
*   **C**alvarial defects (osteolytic skull lesions)
*   **D**iabetes insipidus (due to pituitary stalk infiltration)
*   **E**xophthalmos (due to orbital mass/infiltration)

## Cutaneous Manifestations
Skin involvement occurs in about one-third of childhood cases overall, but in up to 75% of children under 1 year of age. 
*   **Morphology:** Lesions frequently present as greasy, yellow-brown scaly papules that are often purpuric. 
*   **Distribution:** Favors a seborrheic distribution (scalp, major flexures, retroauricular region, presternal area, and trunk).
*   **Other Findings:** Petechiae, crusting, and ulcerations. Gingival lesions and nail changes (e.g., nail fold destruction) can occur and may serve as markers for multisystem disease. Exocytosis of abnormal cells into the epidermis can form macroscopic vesicles that rupture and leave erosions.

## Systemic Manifestations
*   **Bone:** Most common site of involvement overall (especially in ages 5-14). Presents as osteolytic lesions.
*   **High-Risk Organs:** Involvement of the liver, [[spleen]], bone marrow, and [[central nervous system]] denotes a poorer prognosis. 
*   **Complications:** Hepatic infiltration or enlarged portal [[lymph nodes]] can lead to obstructive biliary disease. Bone marrow involvement leads to cytopenias (manifesting clinically as purpura/petechiae).

## Histopathology & Investigations

> [!warning] Diagram Alert
> Histology showing Langerhans cells with kidney-bean shaped nuclei and electron microscopy showing tennis-racket shaped Birbeck granules

### 1. Light Microscopy
*   **Infiltrate:** Dense dermal infiltrate composed of Langerhans cells. These cells feature abundant amphophilic cytoplasm and an eccentric, kidney bean-shaped (reniform) nucleus. 
*   **Epidermotropism:** Prominent exocytosis of histiocytes into the overlying epidermis without a Grenz zone.
*   **Background cells:** The infiltrate is typically polymorphous, accompanied by [[Neutrophil Structure and Function|eosinophils]], [[Leukocyte Classification#Neutrophils|neutrophils]], [[lymphocytes]], and plasma cells. Dermal edema and hemorrhage are highly characteristic.
*   **Older lesions:** May display foam cells and fibrosis, mimicking [[juvenile xanthogranuloma]].

### 2. Immunohistochemistry (IHC)
IHC is essential for confirming the diagnosis and differentiating LCH from non-LCH histiocytoses (like JXG).
*   **Positive Markers:** [[Tumour Markers|S-100]], CD1a, and CD207 (Langerin). 
*   *Note:* Langerin is the most specific marker as it is a protein expressed in the Birbeck granules.

### 3. Electron Microscopy
*   **Birbeck granules:** Pathognomonic intracytoplasmic organelles demonstrating a classic "tennis racket" appearance. 

## Management & Treatment

Treatment is guided by risk stratification: Single-system vs. Multisystem LCH (further divided by the presence or absence of "high-risk" organ involvement).

### Cutaneous / Localized Disease
Patients with skin-limited disease (after ruling out systemic involvement) can often be managed with targeted approaches:
*   **Topical therapies:** Nitrogen mustard, imiquimod (5% cream), or high-potency topical [[Topical and Systemic Corticosteroids|corticosteroids]].
*   **Phototherapy:** [[Psoriasis|PUVA]], Narrowband UVB, or excimer laser.
*   **Systemic agents for skin/mild disease:** [[Thalidomide]] (100 mg/day), oral [[methotrexate]] (20 mg/week), [[azathioprine]], or oral retinoids (acitretin, isotretinoin).

### Multisystem / High-Risk Disease
Patients requiring systemic chemotherapy should be managed under multidisciplinary oncology protocols.
*   **First-line therapy:** Generally includes [[vinblastine]] combined with a systemic corticosteroid.
*   **Targeted therapy:** Vemurafenib (a BRAF inhibitor) is showing dramatic efficacy in patients harboring the BRAF V600E mutation, particularly in refractory or multisystem cases.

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
