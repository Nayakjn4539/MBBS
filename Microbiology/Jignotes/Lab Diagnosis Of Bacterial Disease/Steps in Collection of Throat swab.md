---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 86
---

### Steps in Collection of Throat Swab

Throat swabs are an essential clinical specimen collected for the laboratory diagnosis of respiratory tract infections. They are primarily utilized to isolate and identify bacterial pathogens such as group A beta-hemolytic streptococcus (*Streptococcus pyogenes*) and [[Corynebacterium diphtheriae]]. 

> [!warning] Diagram Alert
> anatomical drawing showing the correct positioning of a swab on the tonsils and posterior pharyngeal wall, avoiding the tongue and uvula

#### Pre-Collection Guidelines
*   **Timing:** Swabs must be collected prior to the administration of any antibiotics.
*   **Patient Preparation:** Collection must be done before the application of any oral antiseptics in the form of gargles.
*   **Quantity:** It is highly recommended to collect two swabs from the site of infection. One swab is dedicated for direct smear examination and the second swab is used for bacteriological culture.

#### Collection Procedure
The collection technique varies slightly based on the presence or absence of visible clinical lesions:

1.  **In the Presence of a Localized Lesion:**
    *   The swab should be rubbed directly over the affected area. 
    *   If a thick, greyish pseudomembrane is formed (classic in [[diphtheria]]), it should be actively scraped with the swab.
2.  **In the Absence of a Localized Lesion:**
    *   If no definite localized lesion is visible, the swabs should be rubbed vigorously over the tonsils and the posterior pharyngeal wall.
    *   *Critical Precaution:* The swab must be withdrawn carefully without touching other mouth parts (like the tongue or buccal mucosa) to prevent contamination from normal oral flora.

**Mnemonic for Swab Positioning:**
Remember **TAP** to collect a proper throat swab without a lesion:
*   **T**onsils
*   **A**void mouth parts
*   **P**osterior pharyngeal wall

#### Transport and Processing
Once collected, the clinical specimens should be transported immediately to the microbiology laboratory. 
*   If a delay is anticipated, specific transport media should be utilized. 
*   For example, Pike's transport medium (which contains blood agar added with crystal violet and sodium azide) is used to transport suspected *Streptococcus pyogenes*.

#### Common Pathogens Detected from Throat Swabs

| Target Pathogen | Notable Laboratory Finding | Diagnostic Purpose |
| :--- | :--- | :--- |
| **Corynebacterium diphtheriae** | Direct Albert's staining of the throat swab may demonstrate metachromatic granules at the ends of the bacilli. | To confirm diphtheria. |
| **[[Streptococcus pyogenes]]** | Streaking the throat swab onto a blood agar plate yields colonies with a wide zone of beta-hemolysis. | To confirm streptococcal pharyngitis ("strep throat"). |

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
