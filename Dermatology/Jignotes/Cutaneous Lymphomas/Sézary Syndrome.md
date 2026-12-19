---
status: pending
tags: []
subject: Dermatology
topic: Cutaneous Lymphomas
up: 296
---

# Sézary Syndrome

### Sézary Syndrome Overview
Sézary syndrome is the leukemic and erythrodermic variant of [[mycosis fungoides]] (MF), which belongs to the broader category of cutaneous T-cell lymphoma (CTCL). Unlike early-stage mycosis fungoides, which is often indolent, Sézary syndrome follows an aggressive clinical course. 

> [!warning] Diagram Alert
> Illustration showing the morphological difference between a normal lymphocyte and a Sézary cell, specifically highlighting the large, deeply convoluted "cerebriform" nucleus

### The Classic Clinical Triad
The diagnosis of Sézary syndrome is classically defined by a triad of clinical and hematological findings:
1. **[[Erythroderma]]**: Generalized cutaneous erythema and [[edema]] accompanied by extreme pruritus. Because of the intense red color of the skin, this presentation is sometimes referred to as *l'homme rouge* (the red man).
2. **Generalized Lymphadenopathy**: Superficial lymphadenopathy is prominent, most frequently involving the cervical, axillary, and inguinal lymph node basins.
3. **Circulating Sézary Cells**: Atypical malignant [[T-lymphocytes]] present in the [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]].

> **Mnemonic: E-L-S Triad**
> **E**rythroderma
> **L**ymphadenopathy
> **S**ézary cells in blood

### Additional Clinical Features
*   **Tissue Changes:** Patients often develop marked thickening of the tissues on the face, neck, and palms.
*   **Nail Manifestations:** The disease can produce hypertrophic nails characterized by subungual hyperkeratosis.

### Pathogenesis and Immunology
*   **Cytokine Profile:** Sézary syndrome is driven by a Th2-dominant environment, characterized by the overproduction of [[Interleukins|interleukin-4]] (IL-4) and interleukin-10 (IL-10). 
*   **Immune Evasion:** This cytokine shift downregulates normal suppressor cell function, allowing the malignant T-cell clone to proliferate unchecked. 
*   **Secondary Risks:** The suppression of normal T-helper cell function leads to significant host immune impairment, making the patient highly susceptible to systemic infections (often [[Sepsis|septicemia]]) and secondary [[Xeroderma Pigmentosum#Malignancies|malignancies]].
*   **Apoptotic Resistance:** The malignant cells demonstrate marked resistance to Fas-ligand and TNF-related apoptosis. 

### Laboratory and Histopathologic Evaluation

| Diagnostic Parameter | Key Findings |
| :--- | :--- |
| **Hematology** | [[Leukocytosis]] can be pronounced, reaching up to 30,000 cells/mm³. |
| **Cytology** | Sézary cells are identified in the [[buffy coat]] of the blood, skin infiltrates, and [[lymph nodes]]. They are abnormal T-helper cells possessing large, dense, deeply convoluted or cerebriform nuclei. |
| **Immunophenotyping** | Peripheral blood demonstrates an increased CD4/CD8 ratio. The malignant circulating cells typically exhibit a specific aberrant phenotype: **CD3+**, **CD4+**, **CD7–**, and **CD26–**. |
| **Histopathology** | Skin biopsies may be histologically indistinguishable from mycosis fungoides (showing epidermotropism and Pautrier's microabscesses). However, in a fair number of patients, the cutaneous histology is non-specific and merely shows a spongiotic dermatitis. Rarely, a sarcoidal tissue reaction may be observed. |
| **Molecular Studies** | T-cell gene rearrangement studies (e.g., DNA hybridization or Southern blot) are utilized to confirm the diagnosis by demonstrating a clonal rearrangement of the T-cell receptor (TCR). |

### Diagnosis
Because the cutaneous histology can sometimes be non-specific (presenting merely as spongiotic dermatitis), the diagnosis heavily relies on combining the clinical evaluation (the classic triad) with advanced hematologic workups. Confirming an elevated CD4/CD8 ratio, isolating circulating CD7-/CD26- cells, and demonstrating T-cell clonality via gene rearrangement studies are standard diagnostic steps.

### Management Principles
Treatment of Sézary syndrome is challenging due to its advanced systemic nature. 
*   **Immunomodulation:** Because multidrug [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] can further exacerbate the patient's existing immune imbalance and prevent the host's immune system from attacking malignant cells, combination immunomodulatory treatment regimens are often prioritized over traditional systemic chemotherapy. 
*   **Advanced Therapies:** Modalities utilized for advanced CTCL include extracorporeal photopheresis, histone deacetylase inhibitors (e.g., vorinostat), interferon alfa, and targeted agents like alemtuzumab. 
*   **Chemotherapy:** Systemic chemotherapy is generally reserved for advanced stages that have failed immunoenhancing protocols.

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
