---
status: pending
tags: []
subject: Pediatrics
topic: Chilhood Malignancies
up: 439
---

### Ewing Sarcoma

**Ewing sarcoma** is a highly malignant, primary bone tumor of childhood and adolescence characterized by a monotonous population of small round blue cells. It is one of the most common malignant chest wall masses and long bone tumors in the pediatric population.

#### Epidemiology & Sites of Origin
*   **Age of Onset**: Most commonly presents in the first to second decade of life (childhood and adolescence).
*   **Gender**: Male predominance.
*   **Common Sites**: 
    *   **Long bones**: Predominantly affects the diaphysis (shaft), though it can occasionally involve the metaphysis. Common locations include the femur (thigh), tibia (leg), and humerus (arm).
    *   **Flat bones**: Commonly involves the pelvis, ribs (presenting as a chest wall mass), and vertebrae.
    *   **Soft Tissues**: Primary extrapleural chest wall tumors can occur.

#### Clinical Features
*   **Local Symptoms**: 
    *   Localized, painful swelling or palpable mass. 
    *   Limp or difficulty bearing weight if the lower extremity is involved.
    *   Progressive bone pain that may disturb sleep.
*   **Systemic Symptoms**: 
    *   Constitutional upset including [[fever]] and weight loss. (Note: The presence of fever and swelling often makes it clinically mimic osteomyelitis).
*   **Metastatic Disease**:
    *   Patients may present with clinically overt metastases.
    *   Common sites of metastasis include the [[Anantomical development of lungs|lungs]], other bones, bone marrow, and [[lymph nodes]].
    *   Intrathoracic growth of a rib lesion can lead to a [[pleural effusion]].

#### Radiological Features
> [!warning] Diagram Alert
> Plain radiograph of a long bone showing a diaphyseal moth-eaten lytic lesion with an onion skin periosteal reaction and an associated soft tissue mass.

*   **Plain radiographs**:
    *   Typically located in the diaphysis.
    *   **Moth-eaten appearance**: Patchy osteolysis caused by multiple small holes of bone destruction.
    *   **Cortical erosion** with a prominent extending soft-tissue mass.
    *   **Periosteal reaction**: Characteristically multilayered or lamellated, producing a classic **onion skin appearance** or onion peel appearance.

#### Pathology & Genetics
*   **Histology**: Characterized by a monotonous population of small round blue cells. It belongs to the family of small round cell tumors.
*   **Immunohistochemistry (IHC)**: Strong membrane expression of the surface glycoprotein **CD99** and positivity for **vimentin**.
*   **Cytogenetics**: A reciprocal chromosomal translocation **t(11;22)(q24;q12)** is pathognomonic and is identified in approximately 85% of cases.

#### Differential Diagnosis
| Diagnosis | Differentiating Features |
| :--- | :--- |
| **[[Osteosarcoma]]** | Typically metaphyseal, predominantly sclerotic lesions, associated with new bone formation yielding a "sun ray appearance" or "sunburst appearance" and "Codman's triangle". |
| **Osteomyelitis** | Can mimic Ewing sarcoma clinically (pain, fever) and radiologically. Requires tissue biopsy and culture to definitively rule out. |
| **[[Langerhans cell histiocytosis]]** | Specifically eosinophilic granuloma, which can present as lytic bone lesions. Distinguished via biopsy. |
| **[[Neuroblastoma]]** | Another small round blue cell tumor, but typically presents as an abdominal mass in infants/toddlers with elevated urinary catecholamines. |

#### Investigations & Staging
*   **Tissue biopsy**: Mandatory for histological confirmation and to distinguish from osteomyelitis and other tumors.
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI)** and **[[Computed Tomographyscan|Computed tomography]] (CT)**: Used to assess the local extent of the primary tumor, including chest wall/rib involvement.
*   **Metastatic Workup**:
    *   **Chest CT scan** to rule out pulmonary metastases.
    *   **PET-CT scan** or **radionuclide bone scan** for skeletal metastases.
    *   **Bone marrow aspiration** and **bone marrow biopsy** to evaluate marrow involvement.

#### Treatment & Prognosis
Treatment requires a multimodal, multidisciplinary approach:
1.  **[[Germ cell tumours of ovary#Chemotherapy|Chemotherapy]]**: Highly responsive to cyclical multi-agent chemotherapy. Standard agents include [[vincristine]], dactinomycin, [[cyclophosphamide]], [[doxorubicin]], ifosfamide, and [[etoposide]].
2.  **Surgical resection**: Local limb-sparing surgery or wide local excision is effective for residual primary disease. [[Amputation]] is rarely indicated.
3.  **[[Breast - Radiotherapy|Radiotherapy]]**: Used for local tumor control if surgical margins are inadequate or in unresectable locations. Requires moderately high doses (5500 to 6000 cGy).
4.  **Advanced/Metastatic Disease**: Treated with high-dose marrow ablative chemotherapy combined with autologous bone marrow rescue (stem cell transplant).

**Prognosis**: With modern multimodal therapy, the 5-year survival rate for localized disease is 60-75%, with better survival generally observed in younger patients (<15 years). Overt metastatic disease carries a less satisfactory prognosis.

***

**Mnemonic to remember Ewing Sarcoma features: "E W I N G S"**
*   **E**leven;Twenty-Two translocation: **t(11;22)**
*   **W**hite cell mimics: **Small round blue cells**
*   **I**nfection mimic: Often misdiagnosed as **osteomyelitis**
*   **N**inety-nine: **CD99** positive
*   **G**iant onion: **Onion skin periosteal reaction**
*   **S**haft of the bone: **Diaphysis** location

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
