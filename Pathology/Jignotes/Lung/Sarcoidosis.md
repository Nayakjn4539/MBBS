---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 527
Date: 2026-10-19
Time: 17:16
video link:
---

# Sarcoidosis

### Definition and Epidemiology
Sarcoidosis (also known as Boeck's sarcoid) is a systemic disease of unknown etiology characterized by the widespread presence of non-caseating epithelioid cell granulomas (referred to as sarcoid granulomas) in the affected tissues and organs. 
*   **Age and Gender:** It has a worldwide distribution and typically affects adults ranging from 20 to 40 years of age. The disease is more commonly seen in middle-aged women.

### Etiology and Pathogenesis
The exact cause remains undiscovered, but it is believed to result from an infectious or non-infectious environmental agent acting upon a genetically susceptible individual. 
*   **Proposed infectious agents:** Triggers may include *[[Acne Vulgaris|Propionibacterium acnes]]*, [[atypical mycobacteria]], and mycobacterial protein from *[[Mycobacterium tuberculosis]]*.
*   **Immunological mechanism:** The disease is driven by a cell-mediated immune mechanism (Type IV hypersensitivity) against an unidentified, poorly degradable antigen.
*   **Cellular changes:** High levels of CD4+ T cells are found in the lavaged fluid from lung lesions. Elevated levels of IL-2 receptors are also detected in both the serum and lavaged fluid from the lungs.
*   **Granuloma formation:** Activated alveolar macrophages secrete specific [[Cytokines|cytokines]] that initiate and promote the formation of the characteristic non-caseating granulomas.

### Morphologic Features
Sarcoidosis can affect various organs and tissues, but the brunt of the disease is predominantly borne by the [[Anantomical development of lungs|lungs]] and [[lymph nodes]]. Other commonly involved sites include the skin, [[spleen]], uvea of the eyes, [[salivary glands]], liver, and bones.

**Gross Pathology**
*   **Lungs & Lymph nodes:** Often presents radiographically as bilateral hilar lymphadenopathy with parenchymal involvement. The lymph nodes are enlarged, discrete, and may become calcified.
*   **Spleen & Liver:** Demonstrates [[Chronic Liver Disease|hepatosplenomegaly]].

**Microscopic Pathology**
*   The diagnostic hallmark in any organ is the non-caseating sarcoid granuloma.
*   These granulomas are composed of epithelioid cells, Langhans giant cells, and foreign body giant cells, and are enclosed peripherally by [[Scleroderma|fibroblasts]].
*   Typically, the granulomas are described as **"naked granulomas"** because they are devoid of a peripheral rim of [[lymphocytes]] or possess a marked paucity of them.
*   In the late stages of the disease, the granuloma is either enclosed by hyalinized fibrous tissue or completely replaced by it.

**Cytoplasmic Inclusions in Giant Cells**
The multinucleate giant cells within the granulomas frequently contain characteristic inclusions:
1.  **Asteroid bodies:**^[![Asteroid Bodies histology](https://thumb.wikimedia.org/wikipedia/commons/thumb/0/03/Asteroid_bodies_high_mag_cropped.jpg/500px-Asteroid_bodies_high_mag_cropped.jpg)] Eosinophilic, star-shaped (stellate) inclusion bodies.
2.  **Schaumann bodies** (or **conchoid bodies**): Basophilic, laminated concretions composed of [[calcium]] and [[Protein|protein]].

> [!warning] Diagram Alert
> Microscopic view of a naked non-caseating granuloma showing multinucleated giant cells containing star-shaped Asteroid bodies and laminated Schaumann bodies

### Clinical Features
Patients may be asymptomatic, with the disease discovered accidentally on a routine chest X-ray or CT scan. When symptomatic, presentations include:
*   **Respiratory Symptoms:** Insidious onset of shortness of breath ([[Common Respiratory symptoms#Dyspnea|dyspnea]]), cough, chest pain, and occasionally [[haemoptysis]].
*   **Constitutional Symptoms:** [[Fever]], fatigue, weight loss, anorexia, and night sweats.
*   **Cutaneous Lesions:** Occur in about a quarter of patients and include [[erythema nodosum]], brown-red jelly-like papules/plaques, and **lupus pernio** (violaceous lesions specifically around the nose, eyes, and cheeks).
*   **Ocular & Glandular Features:** Patients may present with keratoconjunctivitis sicca, iritis, or iridocyclitis. Bilateral involvement of the salivary glands is common; when combined with uveoparotid involvement, it is clinically labeled as **Mikulicz syndrome**.
*   **Musculoskeletal:** Involvement of muscles manifests as muscle weakness, tenderness, and fatigue.

### Laboratory Investigations & Diagnosis
*   **Biochemical markers:** Elevated angiotensin converting enzyme (ACE) in the serum.
*   **Electrolyte abnormalities:** [[Hypercalcemia]] is noted, which can predispose the patient to metastatic calcification.
*   **Exclusion:** Because the morphological patterns of granulomatous diseases can be similar, diagnosis always requires excluding specific etiologic agents like tubercle bacilli using special stains, cultures, and molecular techniques.

### Course, Prognosis, and Complications
*   The disease often follows a chronic progressive course or exhibits alternating periods of spontaneous or steroid-induced remission and activity.
*   Most cases resolve with minimal or no residual manifestations.
*   However, a subset of patients will succumb to progressive pulmonary fibrosis (leading to honeycomb lung) and cor pulmonale (right-sided heart failure).

---

### Differentiating Sarcoidosis vs. Tuberculosis Granulomas

| Feature                   | Sarcoidosis                                            | [[Tuberculosis]]                                         |
| :------------------------ | :----------------------------------------------------- | :------------------------------------------------------- |
| **Necrosis**              | Non-caseating (absent)                                 | Caseating (central granular necrosis)                    |
| **Lymphocytic Rim**       | Absent or sparse ("naked granuloma"),                  | Prominent peripheral rim of lymphocytes                  |
| **Giant Cell Inclusions** | Asteroid bodies and Schaumann bodies commonly present, | Rare to absent                                           |
| **Organisms**             | Sterile (unknown etiology)                             | *Mycobacterium tuberculosis* (Acid-fast bacilli) present |

---

### Funny & Easy Mnemonic
To remember the key features of Sarcoidosis, remember the acronym **SARCOID**:

*   **S** - **Schaumann bodies** & **Skin involvement** (erythema nodosum, lupus pernio)
*   **A** - **ACE** elevated & **Asteroid bodies**
*   **R** - **Restrictive lung disease** & **Respiratory symptoms**
*   **C** - **Calcium** elevated (hypercalcemia) & **CD4+ T cells**
*   **O** - **Ocular involvement** ([[Anterior Uveitis|uveitis]], keratoconjunctivitis sicca)
*   **I** - **Immune-mediated** / **Idiopathic**
*   **D** - **Disease of lymph nodes** (Bilateral hilar lymphadenopathy)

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