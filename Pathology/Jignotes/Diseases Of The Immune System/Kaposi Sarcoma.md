---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 192
---


# Kaposi Sarcoma (KS)

Kaposi Sarcoma is an intermediate-grade (borderline) vascular neoplasm that is definitively caused by human herpesvirus 8 (HHV-8), also known as Kaposi sarcoma herpesvirus (KSHV). It arises from a low-grade malignant proliferation of [[Mechanisms maintining Fluidity of Blood|endothelial cells]]. While KS can present in various clinical settings, it is a hallmark AIDS-defining condition in patients with [[acquired immunodeficiency syndrome]].

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of kaposi sarcoma from hhv-8 infection to endothelial cell proliferation and spindle cell formation

### Epidemiological and Clinical Classification

Based on population demographics, immune status, and risk factors, Kaposi Sarcoma is categorized into four distinct clinical forms:

| **Form of KS** | **Target Population** | **Clinical Presentation & Course** | **Treatment Approach** |
| :--- | :--- | :--- | :--- |
| **Classic KS** | Older men of Mediterranean, Middle Eastern, or Eastern European descent (e.g., Ashkenazic Jews). **Not** associated with [[HIV  AIDS\|HIV infection]]. | Multiple red-purple skin plaques/nodules on distal lower extremities. Indolent course, localized to skin and subcutaneous tissue. | Surgical removal or local therapy. |
| **Endemic African KS** | HIV-seronegative individuals (often boys and young men <40 years) in equatorial Africa. | Can be indolent or aggressive. Involves [[lymph nodes]] and viscera much more frequently than the classic variant. | Radiation or chemotherapy. |
| **Transplant-associated KS** | Solid organ transplant recipients subjected to long-term T-cell immunosuppression. | Aggressive course. Spreads early to involve lymph nodes, mucosa, and visceral organs. | Decreasing the dose of [[immunosuppression]] medications. |
| **AIDS-associated (Epidemic) KS** | Patients with advanced acquired immunodeficiency syndrome (AIDS). | Widespread aggressive lesions affecting skin, mucous membranes, [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]], lymph nodes, and lungs. | Antiretroviral therapy (ART) to boost the immune system. |

### Pathogenesis

The pathogenesis of KS relies heavily on viral mechanisms and host immune status:
*   **Viral Infection**: Over 95% of KS lesions harbor HHV-8. The virus selectively infects endothelial cells.
*   **Immune Evasion and Oncogenesis**: KSHV proteins disrupt the normal control of cellular proliferation and prevent the [[apoptosis]] of endothelial cells. 
    *   The virus produces inhibitors of the tumor suppressor p53.
    *   The virus expresses a viral homologue of cyclin D, driving unregulated cell cycle progression.
*   **Cofactors**: Immunosuppression (e.g., due to HIV or post-transplant drugs) is the most critical cofactor, providing a permissive environment for latently infected endothelial cells to acquire a growth advantage.

### Morphological Features

The lesions of Kaposi Sarcoma typically progress through three distinct morphological stages:

1.  **Patch Stage**:
    *   **Gross**: Red-to-purple, flat macules typically located on the lower extremities.
    *   **Microscopy**: Characterized by irregular, jagged, dilated vascular spaces lined by normal-appearing endothelial cells in the superficial dermis. Often accompanied by a sparse lymphoplasmacytic infiltrate and scattered hemosiderin deposits.
2.  **Plaque Stage**:
    *   **Gross**: Slightly elevated, larger, violaceous plaques.
    *   **Microscopy**: Vascular channels expand and invade into the deeper dermis and subcutaneous tissues. The spaces are lined by plump, spindle-shaped endothelial cells. Noticeable extravasation of red blood cells and accumulation of hemosiderin-laden macrophages.
3.  **Nodular (Tumor) Stage**:
    *   **Gross**: Distinct, raised, dome-shaped solid nodules. May ulcerate and frequently involve lymph nodes and viscera.
    *   **Microscopy**: Sheets of plump, proliferating spindle cells located in the dermis and subcutaneous tissue. The tumor contains small, scattered slit-like vascular spaces containing red blood cells (often displaying "pink droplets" of hyaline material). Marked hemorrhage, numerous hemosiderin-laden macrophages, and [[lymphocytes]] are present.

> [!warning] Diagram Alert
> microscopic illustration comparing the patch plaque and nodular stages of kaposi sarcoma highlighting spindle cells and slit like vessels

### Mnemonic for Kaposi Sarcoma Variants
**"CETA"**
*   **C**lassic (Older Mediterranean/Eastern European men)
*   **E**ndemic (African youth, lymph node involvement)
*   **T**ransplant-associated (Iatrogenic immunosuppression)
*   **A**IDS-associated (Epidemic, widespread, most aggressive)

### Mnemonic for KS Microscopy in Nodular Stage
**"SHRIL"**
*   **S**pindle cells (plump, proliferating)
*   **H**emorrhage
*   **R**BCs in slit-like vascular spaces
*   **I**ron (hemosiderin-laden macrophages)
*   **L**ymphocytes (chronic inflammatory infiltrate)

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
