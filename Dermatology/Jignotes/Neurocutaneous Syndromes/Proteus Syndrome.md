---
status: pending
tags: []
subject: Dermatology
topic: Neurocutaneous Syndromes
up: 253
---

# Proteus Syndrome

#### Overview & Etiology
Proteus syndrome is a rare, sporadic disease named after the Greek god Proteus (the god who could change his shape). Although it is not a true phakomatosis, it is often confused with [[neurofibromatosis]] due to its complex and varied physical presentations.

*   **Genetics & Pathogenesis:** 
    *   The syndrome is associated with the PTEN hamartoma tumor syndrome spectrum, which is caused by germline mutations of the PTEN gene. This spectrum also includes Cowden syndrome, Bannayan-Riley-Ruvalcaba syndrome, and Lhermitte-Duclos syndrome.
    *   Levels of AKT1 gene mutation have also been correlated with the specific types of dermatologic lesions seen in patients with this syndrome.

> [!warning] Diagram Alert
> Clinical photograph or illustration demonstrating asymmetric segmental overgrowth of the limbs and classic cerebriform plantar hyperplasia

#### Clinical Manifestations
The manifestations of Proteus syndrome are highly variable ("protean") and are classically characterized by disproportionate, asymmetric, and distorting segmental overgrowth. 

**1. Dermatologic & Soft Tissue Findings**
*   **Cerebriform plantar hyperplasia:** Highly characteristic overgrowth of the plantar (and occasionally palmar) surfaces. These masses present as connective tissue nevi with a deep, brain-like (cerebriform) grooved surface. 
*   **[[Epidermal nevi]]:** Patients frequently develop verrucous epidermal nevus lesions.
*   **Adipose Abnormalities:** Presentations include fatty overgrowth, multiple lipomas, and paradoxical areas of lipohypoplasia.
*   **Dermal changes:** Patchy dermal hypoplasia and soft tissue subcutaneous masses are commonly observed.

**2. Vascular Anomalies**
*   Patients exhibit a wide array of vascular malformations which can affect multiple vessel types:
    *   Capillary malformations (including nevus flammeus / port-wine stains)
    *   Venous malformations
    *   Lymphatic malformations

**3. Musculoskeletal & Skeletal Anomalies**
*   **Hemihypertrophy:** Unilateral overgrowth of the body or limbs.
*   **Macrodactyly:** Extreme enlargement of the digits.
*   **Bone and Muscle:** Features include hyperostosis, disproportionate hypertrophy of long bones, and muscular hypoplasia.
*   **Macrocephaly:** Enlargement of the head.

**4. Systemic & Visceral Complications**
*   **Neurologic:** [[Seizures]], brain malformations, and [[Somatotropes|intellectual disability]].
*   **Pulmonary:** Bullous lung alterations.
*   **Hematologic:** High risk for [[deep vein thrombosis]].

---

#### Clinical Summary Table

| Organ System | Key Clinical Features |
| :--- | :--- |
| **Skin / Connective Tissue** | Cerebriform plantar hyperplasia (plantar connective tissue nevi), verrucous epidermal nevus, patchy dermal hypoplasia |
| **Soft Tissue / Adipose** | Lipomas, lipohypoplasia, fatty overgrowth, subcutaneous masses |
| **Musculoskeletal** | Asymmetric segmental overgrowth, hemihypertrophy, macrodactyly, hyperostosis, muscular hypoplasia, hypertrophy of long bones |
| **Vascular** | Vascular malformations (capillary, venous, lymphatic), nevus flammeus |
| **Neurologic** | Macrocephaly, seizures, brain malformations, intellectual disability |
| **Other Internal** | Bullous lung alterations, deep vein thrombosis |

---

#### Easy-to-Remember Mnemonic
To recall the protean and varied manifestations of the disease, remember **P-R-O-T-E-U-S**:

*   **P** - **P**lantar cerebriform hyperplasia & **P**TEN mutations
*   **R** - **R**ecklinghausen's confusion (often misdiagnosed as neurofibromatosis)
*   **O** - **O**vergrowth (disproportionate, asymmetric segmental overgrowth)
*   **T** - **T**hrombosis (deep vein thrombosis) / **T**umors (lipomas)
*   **E** - **E**pidermal nevi (specifically verrucous epidermal nevus)
*   **U** - **U**nderlying vascular malformations (capillary, venous, lymphatic)
*   **S** - **S**eizures / **S**keletal anomalies (hyperostosis, macrodactyly)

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
