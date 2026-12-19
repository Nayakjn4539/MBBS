---
status: pending
tags: []
subject: Dermatology
topic: Histiocytoses
up: 305
---

# Generalized Eruptive Histiocytoma

### Generalized Eruptive Histiocytoma (GEH)

Generalized eruptive histiocytoma (also referred to as generalized eruptive histiocytosis) is a very rare form of non-X histiocytosis (or non-Langerhans cell histiocytosis) that typically presents in young adulthood. It follows a strictly benign clinical course and is purely a cutaneous disease.

#### Pathogenesis and Classification
Generalized eruptive histiocytoma exists along a clinical and histological spectrum of the [[juvenile xanthogranuloma]] (JXG) family. Conceptually, this group of non-X histiocytoses ranges from localized, benign disorders to more generalized diseases. Within this overarching classification, generalized eruptive histiocytoma represents a condition that is morphologically monomorphous and generalized. 

> [!warning] Diagram Alert
> Schematic flowchart showing the unifying concept of non-X histiocytoses, positioning generalized eruptive histiocytoma in the monomorphous and generalized category along the disease spectrum

#### Clinical Features and Diagnostic Criteria
The diagnosis of generalized eruptive histiocytoma relies heavily on identifying its characteristic cutaneous presentation and confirming the absence of systemic disease. The core diagnostic criteria include:

*   **Morphology:** Widespread, essentially symmetric, erythematous papules.
*   **Distribution:** Predominantly involves the trunk and proximal extremities.
*   **Sparing:** Characteristically spares the flexor surfaces (flexors).
*   **Mucosal Involvement:** Rarely involves the mucous membranes.
*   **Systemic Involvement:** Complete absence of visceral involvement (no internal organ disease).

#### Associated Conditions
While typically idiopathic and spontaneous, there have been rare reports of generalized eruptive histiocytoma demonstrating rapid progression and subsequent resolution following specific viral infections, such as exanthema subitum ([[roseola infantum]]). 

#### Summary Table

| Clinical Feature | Description |
| :--- | :--- |
| **Disease Category** | Non-X histiocytosis / Juvenile xanthogranuloma family |
| **Typical Age of Onset** | Young adulthood |
| **Primary Lesions** | Symmetric, erythematous papules |
| **Key Locations** | Trunk, proximal extremities |
| **Spared Areas** | Flexor surfaces |
| **Systemic Disease** | Absent visceral involvement |

**Mnemonic to remember the core features of GEH:**
*   **G**eneralized symmetric papules
*   **E**rythematous
*   **H**alts at flexors (spares flexor surfaces) and **H**ealthy viscera (no visceral involvement)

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
