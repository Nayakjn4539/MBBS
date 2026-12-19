---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 962
---

# Chondrosarcoma

**Definition**: Chondrosarcoma is a malignant bone tumour that produces a cartilaginous matrix without any direct osteogenesis (bone formation) by the neoplastic cells. 

**Epidemiology and Location**: 
*   **Age**: It primarily affects older adults, with a peak incidence in the 5th to 7th decades of life (typically **>40 years of age**). 
*   **Gender**: There is a slight male predominance.
*   **Sites**: It preferentially arises in the medulla of the axial skeleton and the proximal ends of long bones. The most frequent sites are the pelvis, shoulder (scapula), ribs, and the proximal ends of the femur and humerus. It rarely involves the distal extremities (hands and feet).

### Classification and Pathogenesis
Chondrosarcoma can be broadly classified into two main groups based on its origin:
1.  **Primary Chondrosarcoma**: Arises *de novo* from previously normal bone. This accounts for the vast majority of cases.
2.  **Secondary Chondrosarcoma**: Arises from the malignant transformation of a pre-existing benign cartilaginous tumour, such as an [[osteochondroma]] (osteocartilaginous exostosis) or an enchondroma. The risk of malignant transformation is notably higher in patients with multiple benign lesions, such as in multiple hereditary exostoses, Ollier disease, or Maffucci syndrome.

### Morphological Features

> [!warning] Diagram Alert
> Gross and microscopic features of chondrosarcoma, illustrating a large, lobulated bluish-white gelatinous mass expanding the bone marrow cavity. The microscopic section highlights atypical pleomorphic chondrocytes with multiple nuclei inside enlarged cartilage lacunae.

**Gross Appearance (Macroscopy)**
*   The tumour presents as a large, bulky, and **lobulated mass** expanding within the bone.
*   The cut surface has a characteristic **bluish-white, translucent, cartilaginous hue** (often described as gelatinous, myxoid, or pearly).
*   Focal areas of chalky white calcification, haemorrhage, and cystic necrosis are frequently present.
*   As the tumour enlarges, it tends to erode the cortical bone and infiltrates extensively into the adjacent soft tissues.

**Microscopic Appearance (Histopathology)**
*   **Matrix**: The tumour cells produce an abundant hyaline cartilaginous matrix or myxoid matrix.
*   **Cellularity**: There is markedly increased cellularity compared to normal cartilage or benign chondromas.
*   **Cellular Atypia**: The malignant chondrocytes display varying degrees of pleomorphism, hyperchromasia, and anisonucleosis.
*   **Lacunar Features**: A classic hallmark is the presence of **plump, atypical chondrocytes**, with many lacunae containing **multiple cells** (binucleated or multinucleated chondrocytes).
*   **Invasion**: The tumour cells aggressively invade the surrounding marrow spaces, permeating and entrapping pre-existing bony trabeculae.

### Histologic Variants
Aside from the conventional type, there are a few rare, distinct variants of chondrosarcoma:
*   **Clear cell chondrosarcoma**: A low-grade variant containing large cells with abundant clear cytoplasm. It typically involves the epiphyses of long bones and can morphologically mimic [[renal cell carcinoma]] metastasis.
*   **Dedifferentiated chondrosarcoma**: Characterised by a low-grade chondrosarcoma abruptly transitioning into a highly anaplastic, high-grade sarcoma (such as an [[osteosarcoma]] or fibrosarcoma). It carries a very poor prognosis.
*   **Mesenchymal chondrosarcoma**: A highly malignant variant characterised by a biphasic pattern consisting of islands of well-differentiated cartilage admixed with sheets of undifferentiated small round blue cells.

### Clinical Features and Spread
*   **Symptoms**: Usually presents as an insidious, progressively enlarging, and painful mass.
*   **Radiologic Findings**: Displays an expansile, osteolytic lesion with characteristic "popcorn", "flocculent", or blotchy calcification and destruction of the bony cortex.
*   **Metastasis**: Spreads primarily via the **haematogenous route**, most commonly to the [[Anantomical development of lungs|lungs]] and liver. Lymphatic spread is rare.
*   **Treatment & Prognosis**: Unlike osteosarcomas, conventional chondrosarcomas are characteristically resistant to [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] and [[Breast - Radiotherapy|radiotherapy]]. The mainstay of treatment is wide surgical excision. The prognosis is heavily dependent on the histologic grade of the tumour (Grade I has an excellent survival rate, whereas Grade III frequently metastasises and has a poor prognosis).

### Comparative Table: Benign Chondroma vs. Chondrosarcoma

| Feature | [[Chondroma]] (Benign) | Chondrosarcoma (Malignant) |
| :--- | :--- | :--- |
| **Age Group** | Young adults (20-40 years) | Older adults (>40 years) |
| **Common Location** | Small bones of hands and feet | Pelvis, ribs, proximal long bones |
| **Tumour Size** | Usually small (<3 cm) | Usually large and bulky (>5 cm) |
| **Cellularity** | Low to moderate | High |
| **Lacunar Cells** | Single, small chondrocyte per lacuna | Multiple, plump chondrocytes per lacuna |
| **Biologic Behaviour**| Well-circumscribed, non-invasive | Infiltrates marrow spaces and soft tissues |

### Mnemonic for Chondrosarcoma
**C.A.R.T.I.L.A.G.E.**
*   **C**entral skeleton (pelvis, ribs, proximal femur)
*   **A**dults older than 40 years
*   **R**esistant to chemotherapy and radiation
*   **T**ranslucent, bluish-white mass
*   **I**nfiltrates into adjacent soft tissue and marrow
*   **L**obulated gross appearance
*   **A**typical chondrocytes (multiple nuclei in one lacuna)
*   **G**rade determines the ultimate prognosis
*   **E**nchondroma / Exostosis (pre-existing benign lesions can undergo malignant transformation)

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
