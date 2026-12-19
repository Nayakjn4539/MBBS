---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 457
---

# Adult-T Cell Lymphoma

# Adult T-Cell Leukemia/Lymphoma (ATLL)

### Definition and Aetiology
Adult T-cell leukemia/lymphoma is a rare, highly aggressive malignancy of mature CD4+ T-lymphocytes (Helper T cells). It is caused by the retrovirus Human T-cell lymphotropic virus-1 (HTLV-1). 
*   **Geographic Distribution:** Endemic in specific regions, primarily Japan, the Caribbean basin, West Africa, and parts of South America.
*   **Latency:** The virus establishes a latent infection and has a very long incubation period, typically taking decades before a small fraction of infected individuals develop the full-blown malignancy. 

> [!warning] Diagram Alert
> flowchart illustrating the pathogenesis of htlv-1 infection leading to adult t-cell lymphoma highlighting the role of the tax protein

### Pathogenesis
The molecular pathogenesis of ATLL involves the complex "hijacking" of normal cellular signaling pathways by the viral genome:
1.  **Viral Oncoproteins:** The unique pX region of the HTLV-1 genome encodes two essential viral oncoproteins: the Tax protein and the REX protein. 
2.  **Role of Tax Protein:** The Tax protein is the primary driver of oncogenesis. It interacts with the transcription factor NF-κB.
3.  **Autocrine Growth Stimulation:** This interaction upregulates the expression of cellular genes controlling T-cell replication, including [[Cytokines|cytokines]] (like [[interleukins]]) and their respective receptors, leading to T-cell proliferation via an autocrine pathway.
4.  **Inactivation of Suppressor Genes:** Tax protein also activates [[Cell Cycle|cyclins]] and functionally inactivates [[tumor suppressor genes]], specifically CDKN2A/p16 and p53, thereby stimulating the cell cycle and preventing apoptosis.
5.  **Clonal Evolution:** Initially, the T-cell proliferation is polyclonal. Over time, the genetically unstable cells acquire additional host cell mutations, leading to the emergence of a monoclonal malignant clone. 

### Clinical Features
Patients with ATLL present with a rapidly progressive and often fatal clinical course. Key clinical manifestations include:
*   **Skin Involvement:** Widespread [[Vitamin A#Cutaneous Lesions|cutaneous lesions]] or skin infiltrates are highly characteristic. 
*   **Systemic Spread:** Patients frequently develop generalized lymphadenopathy and marked [[Chronic Liver Disease|hepatosplenomegaly]]. 
*   **Bone Marrow & Blood:** Marked bone marrow involvement leading to a leukemic phase in the peripheral blood. 
*   **Metabolic Abnormalities:** Severe [[hypercalcemia]] is a classic finding, often due to the release of osteoclast-activating cytokines by the neoplastic cells.
*   **Neurological complications:** HTLV-1 infection may also cause a progressive demyelinating disease of the central nervous system and spinal cord. 

### Morphology and Laboratory Findings
*   **Peripheral Blood Smear:** The diagnostic hallmark is the presence of circulating malignant [[T Cells|T-cells]] with pronounced nuclear pleomorphism. These cells have distinct multilobated nuclei, classically described as flower cells or clover leaf cells. 
*   **Lymph Node Biopsy:** Shows diffuse effacement of the nodal architecture by a pleomorphic population of atypical lymphoid cells.
*   **Immunophenotype:** The neoplastic cells express mature T-cell markers. 
    *   **Positive for:** CD2, CD3, CD4, CD5, and uniquely highly positive for CD25 (the IL-2 receptor α-chain).
    *   **Negative for:** CD7 and CD8. 

### Differential Diagnosis

| Feature | Adult T-cell Leukemia/Lymphoma | [[Mycosis Fungoides]] / [[Sézary Syndrome]] |
| :--- | :--- | :--- |
| **Cell of Origin** | Mature CD4+ T-lymphocytes | Mature CD4+ T-lymphocytes |
| **Aetiology** | HTLV-1 virus | Idiopathic |
| **Pathognomonic Cells** | Flower cells / Clover leaf cells | [[Mycosis Fungoides\|Sézary cells]] (Cerebriform nuclei) |
| **Clinical Presentation** | Aggressive; Skin lesions, lymphadenopathy, hypercalcemia | Indolent initially; Erythroderma, patches, plaques |
| **Key Metabolic Finding** | Hypercalcemia | Normal serum calcium levels |

### Easy to Remember Mnemonic
To recall the most important high-yield facts about **ATLL**, remember the **4 L's** and the **Flower**:
*   **A**dult 
*   **T**-cell
*   **L**ymphadenopathy & Hepatosplenomegaly
*   **L**esions of the Skin
*   **L**ytic bone lesions / Hyperca**L**cemia
*   **L**eukemia (Blood involvement)
*   **FLOWER**: The HTLV-1 virus gives you a bouquet of **Flower cells**.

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
