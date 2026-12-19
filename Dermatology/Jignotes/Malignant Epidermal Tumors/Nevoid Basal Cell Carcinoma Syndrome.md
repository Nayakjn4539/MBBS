---
status: pending
tags: []
subject: Dermatology
topic: Malignant Epidermal Tumors
up: 284
---

# Nevoid Basal Cell Carcinoma Syndrome

### Etiopathogenesis and Genetics

Nevoid Basal Cell Carcinoma Syndrome (NBCCS), widely known as Gorlin syndrome, is a rare autosomal dominant multisystem disorder. 

*   **Genetic Defect:** It is caused by mutations in the PTCH gene (Patched-1), a tumor suppressor gene located on chromosome 9q22. The PTCH gene negatively regulates the sonic hedgehog signaling pathway.
*   **Chromosomal Deletion:** Approximately 6% of NBCCS cases are caused by a deletion of the 9q22 region. These patients present with a more severe phenotype, including severe mental retardation, hyperactivity, overfriendliness with strangers, short stature, neonatal hypotonia, and epicanthic folds.

### Clinical Features

The clinical presentation is highly variable but classically involves the skin, nervous system, bones, and endocrine system. In children, the presence of skin tag-like [[Basal Cell Carcinoma|basal cell carcinomas]] should immediately raise suspicion for NBCCS.

#### Major Criteria
*   **Multiple Basal Cell Carcinomas (BCCs):** More than 2 BCCs or one BCC appearing before 30 years of age.
*   **Odontogenic keratocysts:** Found in the jaw of 74% of patients, typically manifesting by age 20. The number of cysts can range from 1 to 28.
*   **Palmar pits and Plantar pits:** 2 or more pitted depressions on the hands and feet (present in 87% of patients).
*   **Calcification of the falx cerebri:** Lamellar calcification occurring before 20 years of age.
*   **Positive Family History:** Having a first-degree relative with established NBCCS.

*Mnemonic for Major Criteria:* **BOP-FC**
*   **B**CCs (Multiple or early onset)
*   **O**dontogenic keratocysts
*   **P**its on palms/soles
*   **F**amily history
*   **C**alcification of falx cerebri

#### Minor Criteria
*   **Childhood [[medulloblastoma]]**
*   **Lympho-mesenteric cysts** or pleural cysts
*   **Macrocephaly:** Head circumference at or above the 97th percentile (seen in 50% of patients).
*   **Facial abnormalities:** Coarse face (54%), frontal bossing (27%), hypertelorism (42%).
*   **Cleft lip/palate**
*   **Skeletal anomalies:** Vertebral or rib abnormalities (e.g., bifid ribs, pectus deformity in 13%, Sprengel deformity in 11%).
*   **Polydactyly:** Preaxial or postaxial.
*   **Fibromas:** Ovarian or cardiac fibromas.
*   **Ocular abnormalities**

#### Demographic Variations
*   **Caucasians:** Basal cell carcinomas appear early (mean age of 23 years).
*   **African American and Japanese patients:** Palmar pits, odontogenic keratocysts, and skeletal abnormalities are the most common presenting features, while BCCs may not appear until much later in life.

> [!warning] Diagram Alert
> Illustration showing the clinical triad of Gorlin syndrome including palmar pits, jaw cysts, and multiple basal cell carcinomas on the face and trunk

### Diagnosis

The diagnosis of Gorlin syndrome is established clinically based on specific criteria or confirmed via genetic testing. 

| Diagnostic Category | Required Criteria |
| :--- | :--- |
| **Definite NBCCS** | Two major criteria AND one minor criterion <br> *OR* <br> One major criterion AND three minor criteria |

*Note: Genetic testing has revealed that some individuals carrying the PTCH gene mutation may not meet strict clinical diagnostic criteria.*

### Histopathology

The histopathology of BCCs arising in patients with Gorlin syndrome is identical to that of sporadic, non-syndromic BCCs. The solid (nodular) and superficial types are the most frequently encountered histological variants. 

### Differential Diagnosis

NBCCS must be distinguished from other genodermatoses associated with multiple basal cell carcinomas or basaloid tumors:

| Syndrome | Distinguishing Features |
| :--- | :--- |
| **Linear unilateral BCC syndrome** | Linear arrangement of close-set papules at birth; tumors do not increase in size with age. |
| **Bazex-Dupré-Christol syndrome** | X-linked dominant; characterized by follicular atrophoderma of extremities, hypohidrosis, hypotrichosis, and multiple early-onset BCCs. |
| **Multiple hereditary infundibulocystic BCCs** | Autosomal dominant; clinically resembles multiple trichoepitheliomas. Absence of palmar pits and jaw cysts distinguishes it from NBCCS. |
| **Generalized basaloid follicular hamartoma syndrome** | Features basaloid follicular hamartomas instead of true BCCs. Tiny palmar pits are present. (Histological differentiation can be difficult). |
| **Rombo syndrome** | Multiple BCCs, vermiculate atrophoderma, and hypotrichosis. |

### Management

Due to the continuous development of multiple skin cancers, management requires a lifelong, multidisciplinary approach.

1.  **Surgical and Destructive Therapies:** 
    *   Surgical excision is the standard of care for individual tumors.
    *   [[Mohs micrographic surgery]] is highly recommended to preserve normal tissue and minimize scarring, particularly on the face.
    *   Curettage and electrodessication can be used for smaller, superficial lesions.
2.  **Topical and Targeted Medical Therapies:**
    *   **Vismodegib:** A systemic Smoothened (SMO) inhibitor targeting the hedgehog signaling pathway. Highly effective in treating advanced or multiple BCCs in NBCCS patients and shrinking odontogenic keratocysts.
    *   **Topical treatments:** Imiquimod 5% cream and 5-fluorouracil (5-FU) are valuable for managing superficial BCCs.
    *   **Photodynamic therapy (PDT):** Utilizing topical methyl aminolevulinate (MAL) or 5-aminolevulinic acid (ALA) for field treatment and reduction of superficial BCCs.
3.  **Contraindications:** 
    *   **Avoid Ionizing Radiation:** [[Radiation therapy]] is strictly contraindicated for the treatment of BCCs in these patients as it can provoke the explosive development of thousands of new BCCs in the radiation field.
4.  **Surveillance:**
    *   Regular full-body skin examinations.
    *   Baseline and follow-up panoramic dental X-rays for jaw cysts.
    *   Neurological monitoring (especially in children) for early detection of medulloblastoma. 
    *   Genetic counseling for the patient and family members.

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
