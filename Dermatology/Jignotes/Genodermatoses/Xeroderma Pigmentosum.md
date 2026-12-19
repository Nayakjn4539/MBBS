---
status: pending
tags: []
subject: Dermatology
topic: Genodermatoses
up: 246
---

# Xeroderma Pigmentosum

Xeroderma Pigmentosum (XP) is a rare, life-threatening autosomal recessive disorder belonging to the group of genodermatoses. It is primarily characterized by an extreme sensitivity to ultraviolet (UV) radiation due to a fundamental defect in the body's ability to repair DNA damage. 

### Pathogenesis and Genetics
The core pathophysiology of Xeroderma Pigmentosum revolves around a nucleotide excision repair defect. 
* Normally, exposure to [[Radiation Carcinogenesis|ultraviolet light]] induces the formation of cyclobutane-pyrimidine dimers (specifically thymidine dimers) within the DNA of skin cells.
* In healthy individuals, these dimers are identified and excised by the nucleotide excision repair pathway.
* In XP patients, defective DNA thymidine dimer excision repair prevents the removal of these lesions.
* The persistence of these mutations leads to rapid cellular damage, premature aging of the skin, and early carcinogenesis.

### Complementation Groups
XP is genetically heterogeneous and classified into different complementation groups based on the specific gene mutated. 
* Fibroblasts from patients in different groups can correct the excision repair defect when fused together. 
* **Complementation group C**: Patients in this group characteristically remain free of neurologic problems.
* **XP Variant**: A distinct subset of patients exhibits normal excision repair but has a defect in DNA polymerase eta, which is required for bypassing UV-induced DNA lesions during replication.

> [!warning] Diagram Alert
> A pathophysiological flowchart illustrating UV radiation causing thymidine dimers in DNA, followed by a block in the nucleotide excision repair pathway, leading to mutation accumulation and subsequent skin cancer development

### Clinical Features
The clinical manifestations of XP span multiple organ systems, predominantly affecting areas exposed to sunlight. The median age of onset for skin findings is typically before 2 years of age.

| Organ System | Clinical Manifestations |
| :--- | :--- |
| **Dermatologic** | - Extreme sun sensitivity with severe burning or blistering on minimal exposure <br> - Early appearance of lentigines and freckles (often before age 2) <br> - Marked poikiloderma (atrophy, telangiectasia, and pigmentary changes) <br> - **10,000-fold increased risk** of developing skin cancer before age 20 <br> - High incidence of [[basal cell carcinoma]] (BCC) and [[squamous cell carcinoma]] (SCC) (seen in 45% of patients) <br> - Development of [[malignant melanoma]] (seen in 5% of patients) <br> - Most tumors concentrate on the head and neck |
| **Ophthalmologic** | - Occurs in roughly 40% of patients <br> - Photophobia <br> - Ectropion (outward turning of the eyelid margin) <br> - Corneal opacity and keratitis <br> - Ocular neoplasms (e.g., squamous cell carcinoma of the conjunctiva) |
| **Neurologic** | - Progressive neurologic degeneration is seen in about 20% of patients <br> - Symptoms may include cognitive impairment, hearing loss, spasticity, and ataxia |
| **Systemic** | - Increased risk for internal malignancies |

### Mnemonic for Xeroderma Pigmentosum
To remember the core features of XP, use the mnemonic **DEFECTS**:
* **D**NA repair is broken (nucleotide excision repair defect)
* **E**ye abnormalities (photophobia, ectropion, corneal opacity)
* **F**reckling and lentigines in sun-exposed areas early in life
* **E**xtreme sensitivity to UV light
* **C**ancers of the skin (basal cell carcinoma, squamous cell carcinoma, malignant melanoma)
* **T**hymidine dimers accumulate
* **S**ystemic neurologic degeneration (in 20% of patients)

### Diagnosis
* **Clinical Suspicion**: Prompted by severe sunburns in infancy, early generalized freckling, and premature skin cancers.
* **Laboratory Confirmation**: 
    * Fibroblast culture assays measuring unscheduled DNA synthesis post-UV exposure.
    * Gene sequencing to identify specific genetic mutations and determine the exact complementation group.

### Management and Treatment
Management is multidisciplinary and focuses exclusively on strict prevention and early destruction of premalignant/malignant lesions, as there is currently no cure.

#### 1. Preventive Measures
* **Absolute photoprotection**: The single most essential intervention. Patients must avoid UV exposure using comprehensive sunscreen, protective UV-blocking clothing, and UV-blocking window films.
* **Systemic Chemoprevention**: Oral Isotretinoin (e.g., isotretinoin, acitretin) are used to prevent the appearance of new cancers. *Note:* They have significant side effects, and a severe rebound in the number of cancers typically occurs when the drug is discontinued.

#### 2. Tumor Management
* Active surveillance for skin cancers every 3 to 6 months.
* **Surgical & Destructive**: Individual tumors should be excised. Pre-malignant lesions or superficial tumors can be destroyed using cryotherapy.
* **Topical Chemotherapy**: Topical imiquimod or topical 5-fluorouracil (5-FU) can be utilized for field therapy or superficial neoplasms.

#### 3. Emerging Therapies
* **Enzyme Replacement**: Topical application of recombinant liposomal encapsulated T4 endonuclease V. This enzyme directly repairs UV-induced cyclobutane-pyrimidine dimers and represents a highly promising targeted therapy.
* **[[Gene therapy and application of genetics in medicine|Gene therapy]]** is currently being pursued in clinical research as a potential long-term solution.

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
