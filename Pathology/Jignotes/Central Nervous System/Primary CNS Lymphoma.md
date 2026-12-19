---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1073
---

# Primary CNS Lymphoma

### Overview and Epidemiology
Primary CNS Lymphoma is a malignant neoplasm arising within the Central Nervous System without concurrent systemic involvement. It must be distinguished from secondary involvement of the brain by a disseminated [[Non-Hodgkin lymphoma|non-Hodgkin's lymphoma]]. 
*   **Incidence:** The incidence has shown a significant rising trend, primarily linked to the increased prevalence of [[AIDS]] and other immunosuppressed conditions. It accounts for approximately 4% of major CNS diseases in HIV-infected individuals.
*   **Age and Gender:** In immunocompetent patients, it predominantly occurs in men above the 5th decade of life. In immunocompromised patients, it tends to present at a much younger age.

### Etiology and Pathogenesis
*   **Immunodeficiency Association:** There is a strong association between Primary CNS Lymphoma and acquired immunodeficiency, particularly HIV encephalopathy and post-transplant states.
*   **Viral Oncogenesis:** In the setting of severe T-cell immunodeficiency, the pathogenesis is strongly linked to latent infection with the [[Epstein-Barr virus]] (EBV). EBV acts as an oncogenic driver, immortalizing B cells and leading to the monoclonal proliferation of malignant lymphocytes within the immune-privileged environment of the brain.

### Morphologic Features
The pathological diagnosis of Primary CNS Lymphoma relies on distinct gross and microscopic characteristics.

> [!warning] Diagram Alert
> Illustration showing the periventricular location of a tumor mass in the brain, alongside a microscopic view demonstrating the angiocentric growth pattern of atypical lymphocytes around a central blood vessel

#### Gross Pathology
*   **Location:** The tumors are frequently located in the deep white matter, specifically in a periventricular location. 
*   **Appearance:** They may appear as singular or multiple masses that can be **nodular** or **diffuse**.
*   **Border:** The lesions often show poorly defined margins, blending into the surrounding brain parenchyma, sometimes with areas of central necrosis.

#### Microscopic Pathology
*   **Growth Pattern:** Characteristically, the tumor exhibits an **angiocentric growth pattern**, where malignant lymphoid cells densely infiltrate and concentrate concentrically around small cerebral blood vessels.
*   **Special Stains:** A reticulin stain is highly effective in highlighting this concentric, perivascular distribution, demonstrating a network of reticulin fibers separating the tumor cells around the blood vessels.
*   **Cellular Characteristics:** 
    *   Typically, the neoplasm presents as a **diffuse large cell type** lymphoma.
    *   The tumor cells display high nuclear-to-cytoplasmic ratios, prominent nucleoli, and marked pleomorphism.
    *   There is characteristically **high mitotic activity**, reflecting the rapid and aggressive growth rate of the tumor.
*   **Lineage:** The vast majority of these tumors are of the **B-cell type** (specifically, [[diffuse large B-cell lymphoma]]).

### Clinical Features and Prognosis
*   **Clinical Presentation:** Patients typically present with focal neurologic deficits, neuropsychiatric symptoms, signs of increased intracranial pressure (headaches, vomiting, papilledema), and seizures depending on the exact anatomic location of the mass.
*   **Prognosis:** The prognosis of Primary CNS Lymphoma is generally poor, especially in the context of underlying immunosuppression, owing to its highly aggressive biological behavior and deep-seated brain involvement.

### Quick Review Table

| Feature | Description |
| :--- | :--- |
| **Cell Origin** | Primarily B-cell type |
| **Major Risk Factor** | AIDS, [[immunosuppression]] |
| **Associated Virus** | Epstein-Barr virus (EBV) |
| **Gross Location** | Periventricular location |
| **Microscopic Hallmark** | Angiocentric growth pattern |
| **Useful Special Stain** | Reticulin stain (highlights vascular-centric growth) |
| **Prognosis** | Poor / Highly aggressive |

### Mnemonic for Quick Recall
To remember the key characteristics of Primary CNS Lymphoma, remember the acronym **P-A-V-E-B**:
*   **P** - **Periventricular location**
*   **A** - **AIDS** associated (common in immunodeficiency)
*   **V** - **Vascular/Angiocentric growth pattern**
*   **E** - **Epstein-Barr virus** (EBV) driven
*   **B** - **B-cell type** (Diffuse large B-cell)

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
