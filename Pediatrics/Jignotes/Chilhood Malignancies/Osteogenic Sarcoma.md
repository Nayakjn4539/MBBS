---
status: pending
tags: []
subject: Pediatrics
topic: Chilhood Malignancies
up: 438
---

# Osteogenic Sarcoma

**Question:** Discuss the epidemiology, etiology, clinical features, diagnostic evaluation, and management of Osteogenic Sarcoma ([[Osteosarcoma]]) in the context of Childhood Malignancies.

### **Osteogenic Sarcoma (Osteosarcoma)**

#### **Epidemiology**
* **Age:** Peak incidence occurs during adolescence (second decade of life), which correlates directly with the period of rapid bone growth.
* **Sex:** There is a notable male predominance. 
* **Most common type:** It is one of the two major malignant bone tumors in children and adolescents, alongside [[Ewing's sarcoma]].

#### **Etiology and Risk Factors**
The exact cause is unknown, but several significant risk factors are implicated:
* **Genetic Syndromes:** Associated with germline mutations of [[tumor suppressor genes]]. Key examples include mutations of the **retinoblastoma (RB1) gene** and the **p53 gene** (seen in **[[TP53 gene#Li-Fraumeni Syndrome|Li-Fraumeni syndrome]]**, which causes an increased incidence of [[breast cancer]], soft tissue sarcoma, [[leukemia]], etc.).
* **Prior [[Radiation Therapy]]:** High-dose radiation (e.g., past treatment for [[Ewing sarcoma]] or brain tumors) strongly predisposes individuals to develop secondary osteosarcoma inside or outside the radiation field.
* **Pre-existing Bone Lesions:** [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|Malignant transformation]] can occasionally occur in benign bone lesions such as Paget disease, multiple hereditary exostoses, [[fibrous dysplasia]], and enchondromatosis.

#### **Site of Involvement**
* **Location:** The tumor characteristically arises in the **metaphysis** of **long bones**.
* **Specific Bones:** The distal femur and proximal tibia (around the knee) are the most frequent sites, followed by the proximal humerus and middle/proximal femur. Involvement of flat bones (e.g., pelvis, vertebrae, [[mandible]]) is rare but can occur.

#### **Clinical Features**
* **Local Symptoms:** Patients typically present with a localized **painful swelling**, **limb pain**, or a **painful limp**. The pain is often worse at night. 
* **Diagnostic Delay:** The initial symptoms are frequently misattributed to a sporting injury, trauma, or [[Hospital Infection Control|infection]], which can delay the correct diagnosis by months.
* **Metastasis:** Metastatic spread occurs early, predominantly via hematogenous routes to the **[[Anantomical development of lungs|lungs]]** and other **bones**. 

#### **Diagnostic Evaluation**
> [!warning] Diagram Alert
> radiograph showing sunburst appearance and codman triangle at the metaphysis of a long bone

* **Plain Radiography (X-ray):** The initial step in evaluation. Findings include mixed sclerotic lesions and lytic bone lesions in the metaphysis. 
  * **Sunburst appearance / Sun ray appearance:** Caused by the early breach of the cortex with the extension of the tumor under the periosteum, leading to spiculated periosteal reaction.
  * **Codman's triangle:** Represents the elevation of the periosteum at the extreme margins of the tumor.
* **Magnetic Resonance Imaging (MRI):** The preferred imaging modality to evaluate the extent of the local disease and to plan surgical resection.
* **Metastatic Workup:** A chest CT scan and a radionuclide bone scan (or 18FDG-PET) must be performed to detect metastatic disease (especially pulmonary metastases).
* **Biopsy:** Mandatory for definitive diagnosis. Histopathology demonstrates highly malignant pleomorphic spindle cells characterized by **malignant osteoid formation**.

#### **Differential Diagnosis**
* Ewing's sarcoma (typically diaphyseal, "onion peel" reaction)
* Infections Of Bone (often associated with fever/infection signs)
* Exuberant callus formation after a fracture in conditions like [[Neural Tube defects|spina bifida]] or [[osteogenesis imperfecta]]

#### **Treatment and Management**
Management involves a multidisciplinary approach combining systemic and local therapies. **Notably, Osteosarcoma is unresponsive to [[Breast - Radiotherapy|radiotherapy]]**.

1. **Systemic Chemotherapy:**
   * Usually administered as neo-adjuvant chemotherapy (before surgery) to shrink the tumor and treat micrometastases, followed by adjuvant chemotherapy (after surgery).
   * Common chemotherapeutic agents used include **[[doxorubicin]]**, **[[cisplatin]]**, **ifosfamide**, **[[cyclophosphamide]]**, and **high dose methotrexate**.
2. **Surgical Resection:** 
   * Complete surgical resection is the cornerstone of local control. 
   * **Limb-sparing surgery:** Wide local resection of the primary tumor is attempted whenever strict oncological and surgical criteria are met. The excised bone segment is reconstructed with a prosthesis or bone graft.
   * **[[Amputation]]:** Resorted to only if limb preservation is not possible (e.g., massive neurovascular involvement). 

#### **Prognosis**
With the current implementation of aggressive multiagent [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] combined with surgery, more than two-thirds (60-75%) of patients presenting without [[metastasis]] achieve a cure. The presence of metastasis at diagnosis carries a poorer prognosis.

---

ðŸ’¡ **Mnemonic to remember Osteogenic Sarcoma Features:**
Think of **OSCAR**:
* **O**steoid formation (malignant cells producing osteoid)
* **S**unburst appearance / **S**un ray on X-ray
* **C**odman's triangle
* **A**dolescents (peak age of onset)
* **R**adiation history or **R**B1 gene mutation (key risk factors)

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
