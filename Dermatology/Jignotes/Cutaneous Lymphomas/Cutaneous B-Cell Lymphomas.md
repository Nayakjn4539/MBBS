---
status: pending
tags: []
subject: Dermatology
topic: Cutaneous Lymphomas
up: 298
---

# Cutaneous B-Cell Lymphomas

## Overview
*   **Epidemiology**: Cutaneous B-cell lymphomas comprise approximately 25% of all primary cutaneous non-Hodgkin lymphomas.
*   **Pathology**: The morphological appearance of the malignant lymphocytes is identical to those seen in lymph node-based lymphomas; however, their clinical behavior and immunophenotypic profiles are distinctly different.
*   **Cell of Origin**: Most primary types are composed of cells showing morphologic characteristics of [[B cells]] typically found in the marginal zone or germinal centers of [[lymph nodes]].
*   **Classification**: Due to the unique nature of cutaneous presentations, classification systems based strictly on lymph node histology are of limited benefit. The [[World Health Organization#World Health Organization|World Health Organization]] (WHO) has incorporated the European Organization for Research and Treatment of Cancer (EORTC) classification specifically designed for primary cutaneous lymphomas. 

## Clinical Features
*   **Primary Lesions**: Typically present as violaceous papules or violaceous nodules.
    *   > [!warning] Diagram Alert
> Clinical photograph showing violaceous nodules and plaques typical of cutaneous B-cell lymphoma
*   **Secondary Lesions**: Secondary cutaneous B-cell lymphomas occur when systemic [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]] (originating in lymph nodes or other sites) metastasize to the skin. The cutaneous lesions mirror the primary disease clinically and histologically, but carry a generally poor prognosis.
    *   *Clinical Pearl*: It is critical to evaluate any patient with suspected primary cutaneous B-cell lymphoma to exclude systemic involvement.

## Specific Subtypes

### 1. Primary Cutaneous Follicle Center Lymphoma
*   **Prognosis**: Excellent; survival rates approach 100% for typical presentations.
*   **Histology**: Composed of a mix of centroblasts (uncleaved nuclei with a peripheral nucleolus) and centrocytes (cleaved nuclei with a peripheral nucleolus). 
*   **Variants**:
    *   **Diffuse Form**: More common. Neoplastic cells retain a normal BCL-6+ phenotype but typically lose expression of CD10.
    *   **Follicular Form**: Features irregularly shaped, asymmetric follicles crowded together (resembling a jigsaw puzzle). Cells stain positive for both BCL-6 and CD10, demonstrating neoplastic cells that have "wandered" beyond the follicle center. Elongated, "carrot-shaped" nuclei are common, and CD21 staining reveals defects in the dendritic cell network within the follicle.

### 2. Intravascular Large B-Cell Lymphoma
*   **Synonyms**: Malignant angioendotheliomatosis, angiotropic large cell lymphoma.
*   **Cutaneous Manifestations**: Often subtle and non-specific. May present as livedo reticularis-like lesions, telangiectatic patches, or sclerotic plaques. Characteristic changes can even be detected on biopsies of normal-appearing skin.
*   **Systemic Symptoms**: Patients often present with [[fever of unknown origin]]. Prominent central nervous system symptoms (e.g., progressive dementia, cerebrovascular ischemic events) may precede cutaneous findings by many months.

### 3. Plasmacytoma (Multiple Myeloma)
*   **Overview**: True cutaneous plasmacytomas are rare, occurring in only 2% of patients with [[multiple myeloma]].
*   **Pathogenesis**: May arise via direct extension from an underlying bone lesion or at sites of trauma (e.g., biopsies, intravenous catheters)—a phenomenon termed inflammatory oncotaxis.
*   **Prognosis**: When secondary to advanced multiple myeloma, the prognosis is poor. Occasionally, skin lesions are the initial finding leading to the multiple myeloma diagnosis.
*   *Note*: Many lesions formerly classified as primary cutaneous plasmacytomas are now recognized as plasma cell-rich primary cutaneous marginal-zone lymphoma.

## Treatment and Management
Treatment selection heavily depends on the clinical grade and classification of the lymphoma.

| Lymphoma Grade | Treatment Modalities | Examples |
| :--- | :--- | :--- |
| **Indolent Forms** | [[Radiation therapy]] (typically first-line), surgical excision, [[rituximab]], intralesional corticosteroids | Primary cutaneous follicle center lymphoma (non-leg type) |
| **Higher-Grade Forms** | Systemic chemotherapy (e.g., anthracycline-containing regimens combined with rituximab) | Leg-type diffuse large B-cell lymphoma, primary cutaneous follicle center lymphoma on the leg, precursor B-cell lymphoblastic lymphoma |

**Mnemonic for High-Grade Skin B-Cell Lymphomas requiring systemic chemo:** 
**L A P** 
- **L**eg-type ([[diffuse large B-cell lymphoma]])
- **A**ggressive/Leg location (primary cutaneous follicle center lymphoma on the leg)
- **P**recursor (precursor B-cell lymphoblastic lymphoma)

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
