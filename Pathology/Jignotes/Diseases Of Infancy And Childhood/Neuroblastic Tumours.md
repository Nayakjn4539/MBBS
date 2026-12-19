---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 351
---

# Neuroblastic Tumours

### Overview and Pathogenesis
Neuroblastic tumours are a group of paediatric neoplasms derived from primordial neural crest cells that typically populate the sympathetic ganglia and the [[adrenal medulla]]. 
*   **[[Neuroblastoma]]** is the most common extracranial solid tumour of childhood and the most frequently diagnosed malignancy in infants.
*   The median age at diagnosis is 18 months, with approximately 40% of cases presenting in infancy.
*   **Genetic Basis:** Most cases are sporadic, but 1% to 2% are familial. 
    *   Familial cases frequently harbor germline mutations in the anaplastic lymphoma kinase gene (ALK gene).
    *   Somatic gain-of-function ALK mutations are found in about 10% of sporadic cases.
    *   Amplification of the MYCN proto-oncogene (located on chromosome 2p23-p24) is a critical genetic lesion driving aggressive forms of the disease.

### Clinical Presentation
The clinical manifestations largely depend on the site of the primary tumour, extent of metastatic spread, and endocrine activity:
*   **Common Sites:** About 40% arise in the adrenal medulla. Other common sites along the sympathetic chain include the paravertebral region of the abdomen (25%) and the posterior mediastinum (15%). They can also arise in the neck, pelvis, or within the brain (cerebral neuroblastomas).
*   **Local Symptoms:** Patients often present with abdominal distension, a palpable abdominal mass, fever, and weight loss. 
*   **Metastatic Spread:** Occurs early and widely via haematogenous and lymphatic routes.
    *   Common sites include the liver, [[Anantomical development of lungs|lungs]], bones (especially the skull), and bone marrow.
    *   Metastasis to the periorbital region commonly presents as [[proptosis]] and ecchymosis.
    *   Disseminated disease in neonates can cause multiple cutaneous metastases, resulting in a deep blue discolouration of the skin, classically termed a **blueberry muffin baby**.
*   **Endocrine Manifestations:** About 90% of these tumours secrete [[catecholamines]]. 
    *   Diagnosis is aided by detecting elevated blood levels of catecholamines or elevated urinary metabolites like **vanillylmandelic acid (Vanillylmandelic acid)** and **homovanillic acid (HVA)**. 
    *   Despite high catecholamine levels, severe [[Systemic hypertension|hypertension]] is remarkably less frequent compared to pheochromocytomas.
    *   Rarely, patients may develop a carcinoid-like syndrome featuring watery diarrhoea, skin flushing, and hypokalaemia.

### Morphologic Features
The pathology of neuroblastic tumours exists on a spectrum, reflecting varying degrees of maturation. 

#### Gross Morphology
*   Size varies extensively from minute nodules—so-called **in situ neuroblastomas** (which often spontaneously regress)—to large masses weighing over 1 kg.
*   Tumours may be encapsulated, but classic neuroblastomas are often highly infiltrative, invading surrounding structures like the kidneys, renal vein, vena cava, and enveloping the aorta.
*   The cut surface is typically soft and grey-tan, frequently exhibiting extensive areas of [[Tissue Necrosis|necrosis]], cystic softening, and [[haemorrhage]]. 
*   Foci of punctate intratumoral calcification may be palpated.

#### Microscopic Morphology
*   **Neuroblastoma:** Categorised as a classic **small round blue cell tumour**. Composed of solid sheets of small, primitive cells with dark, hyperchromatic nuclei, scant cytoplasm, and poorly defined cell borders. High mitotic activity and karyorrhexis (nuclear breakdown) are prominent.
    *   **Neuropil:** A faintly eosinophilic fibrillary background material corresponding to neuritic processes of the primitive neuroblasts.
    *   **Homer-Wright pseudorosettes:** A diagnostic hallmark where tumour cells are concentrically arranged around a central space filled with neuropil.
*   **Ganglioneuroblastoma:** Exhibits spontaneous or therapy-induced maturation. Admixed with primitive neuroblasts are larger cells containing abundant cytoplasm, large vesicular nuclei, and prominent nucleoli, representing maturing ganglion cells.
*   **Ganglioneuroma:** The most well-differentiated lesion, mostly composed of large mature-appearing ganglion cells with few to no residual neuroblasts. Accompanied by abundant schwannian stroma composed of [[Leprosy|Schwann cells]] (which harbour the same genetic alterations).

> [!warning] Diagram Alert
> A histological illustration comparing the undifferentiated small round blue cells and Homer-Wright pseudorosettes of Neuroblastoma against the mature ganglion cells and abundant stroma of Ganglioneuroma.

### Laboratory and Immunohistochemical Markers
*   **Neuron-specific enolase (NSE)** (Positive)
*   **Neurofilaments (NF)** (Positive)
*   **Chromogranin** (Positive)
*   **PHOX2B transcription factor** (Positive)

### Prognostic Factors & Risk Stratification
Prognosis relies heavily on clinical and molecular factors. The presence of MYCN amplification aggressively overrides other parameters, categorising the tumour as high-risk irrespective of age or stage.

| Parameter | Favourable Prognosis | Unfavourable Prognosis |
| :--- | :--- | :--- |
| **Age at Diagnosis** | < 18 months | > 18 months |
| **Histology** | Schwannian stroma present; Evidence of gangliocytic differentiation | Absent schwannian stroma; Undifferentiated |
| **Mitosis-Karyorrhexis Index (MKI)** | Low (< 200 per 5000 cells) | High (> 200 per 5000 cells) |
| **DNA Ploidy** | Hyperdiploid (whole-chromosome gains) | Near-diploid (segmental chromosome losses) |
| **MYCN gene** | Not amplified | Amplified |
| **Chromosome 1p or 11q** | Normal / No loss | Loss of 1p or 11q |
| **Receptor Expression** | TRKA expression present | TRKB expression present |

*[Table compiled from source data: 595, 597]*

> **Mnemonic for Favourable Prognosis:** 
> **"HATS off to a good prognosis!"**
> **H** - **H**yperdiploid (DNA ploidy)
> **A** - **A**ge < 18 months
> **T** - **T**RKA expression
> **S** - **S**chwannian stroma present

> **Mnemonic for High-Risk/Unfavourable Genetics:**
> **"1, 2, 11... Oh Heaven!"**
> Loss of chromosome **1p**
> Amplification of chromosome **2p** (MYCN)
> Loss of chromosome **11q**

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
