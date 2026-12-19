---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 762
---


# Spermatocytic Tumour of Testis (Spermatocytic Seminoma)

Spermatocytic seminoma is a distinct subtype of germ cell tumour of the testis. It is classified separately from the more common classic seminoma due to its unique and differing clinicopathological profile.

### Epidemiology and Clinical Presentation
*   **Incidence:** It is an uncommon neoplasm, accounting for approximately 4% to 6% of all seminomas.
*   **Age of Onset:** It characteristically affects older men, with a peak age of presentation being **more than 65 years**.
*   **Presentation:** Patients typically present with a large testicular swelling.

### Biological Behavior and Prognosis
*   **Growth Rate:** It is characteristically a slow-growing tumour.
*   **Metastatic Potential:** Unlike other testicular malignancies, it rarely metastasizes.
*   **Prognosis:** Because of its indolent nature and lack of spread, it carries an **excellent prognosis**.

### Gross Morphology
*   **Size:** Generally presents as a mass that is notably larger than a typical classic seminoma.
*   **Cut Surface:** On cross-section, the tumour appears **pale grey, soft, and friable**.

### Microscopic Features (Histopathology)
The histopathological hallmark of a spermatocytic seminoma is the simultaneous presence of **three distinct cell populations**. 

> [!warning] Diagram Alert
> microscopic view of spermatocytic seminoma illustrating the three distinct cell populations: medium-sized cells, small cells, and giant cells

| Cell Type | Morphological Features |
| :--- | :--- |
| **Medium-sized cells** | This is the predominant cell type; it features a round [[nucleus]] and an eosinophilic [[cytoplasm]]. |
| **Smaller cells** | These cells closely resemble a secondary spermatocyte; they are characterized by a scanty eosinophilic cytoplasm. |
| **Giant cells** | These can be either multinucleated or mononuclear cells; they characteristically feature prominent, coarse chromatin. |

> **Mnemonic for Microscopic Cell Types in Spermatocytic Seminoma:**
> Remember the **MSG** cells:
> *   **M** - **M**edium-sized cells
> *   **S** - **S**mall cells (like spermatocytes)
> *   **G** - **G**iant cells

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
