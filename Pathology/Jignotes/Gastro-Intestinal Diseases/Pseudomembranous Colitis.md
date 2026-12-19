---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 603
---

# Pseudomembranous Colitis
**Synonyms:** Antibiotic-associated diarrhoea, Membranous colitis.

#### Aetiopathogenesis
*   **Causative Organism:** [[Clostridium difficile]] (*C. difficile*).
*   **Primary Trigger:** Administration of long-term or broad-spectrum antibiotics (e.g., [[Cephalosporin]]).
*   **Mechanism of Injury:**
    1.  Under normal, healthy conditions, the normal commensal microbiota (gut flora) outcompetes pathogenic bacteria, preventing them from over-multiplying. 
    2.  Antibiotic treatment reduces this vital competition by destroying the normal intestinal flora.
    3.  This disturbance allows the rapid proliferation and overgrowth of *C. difficile* within the intestines.
    4.  The multiplying bacteria release bacterial toxins that cause extensive mucosal damage, ultimately leading to the clinical syndrome of pseudomembranous colitis.

#### Morphological Features
*   **Gross Pathology:** The affected colonic surface is covered by a characteristic yellow membrane (pseudomembrane) composed of inflammatory exudate.
*   **Microscopy:** 
    *   Histopathologically, the lesions demonstrate a classic volcano-like appearance.
    *   There is an eruption of a neutrophilic exudate bursting out of the affected colonic crypts.
    *   This purulent exudate spreads laterally over the mucosal surface to form the false membrane.

> [!warning] Diagram Alert
> microscopic view showing the typical volcano like appearance with erupting neutrophilic exudate forming a yellow pseudomembrane over the colonic mucosa

#### Diagnosis
*   **Molecular Testing:** The preferred diagnostic method includes PCR assays that specifically detect the *C. difficile* toxin in the patient's stool.

#### Mnemonic to Remember Pseudomembranous Colitis
**C. DIFF**
*   **C** - Cephalosporins (and other long-term antibiotics) act as the primary trigger.
*   **D** - [[Diarrhoea]] (classic clinical presentation as antibiotic-associated diarrhoea).
*   **I** - Intestinal normal commensal microbiota is reduced or destroyed.
*   **F** - Formation of a yellow membrane (pseudomembrane).
*   **F** - Fiery volcano-like appearance on microscopy due to erupting exudate.

#### Key Summary Table
| Feature | Description |
| :--- | :--- |
| **Causative Agent** | Clostridium difficile |
| **Predisposing Factor** | Long-term antibiotic therapy (e.g., Cephalosporins) |
| **Pathogenesis** | Reduction of normal commensal microbiota $\rightarrow$ Release of bacterial toxins |
| **Microscopic Hallmark** | Volcano-like appearance with a yellow neutrophilic exudate |
| **Diagnostic Test** | PCR assays for toxin detection |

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
