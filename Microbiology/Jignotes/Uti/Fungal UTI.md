---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 593
---

# Fungal UTI

### Etiology of Fungal UTIs

Fungal Urinary Tract Infections (UTIs) are primarily opportunistic infections that occur when the normal microbial flora is disrupted or the host's immune defenses are compromised. 

*   ***[[Candida albicans]]***: The most common causative agent for fungal UTIs, especially in nosocomial settings.
*   **Other *Candida species***: *Candida glabrata*, *Candida krusei*, and *Candida tropicalis* can also act as opportunistic pathogens.

### Pathogenesis and Routes of Infection

Fungi can invade the urinary tract via two primary routes:

1.  **Ascending Route (Retrograde Infection):**
    *   Most common in hospitalized patients with indwelling *urinary tract catheters*.
    *   Fungi colonize the catheter, form a *biofilm*, and ascend through the urethra into the *[[bladder]]* (causing *[[cystitis]]*) and potentially to the *kidneys* (causing *[[pyelonephritis]]*).
2.  **Descending Route (Hematogenous Spread):**
    *   Fungi from a distant primary site (or from intravenous lines) enter the bloodstream, causing *fungemia* / *[[systemic candidiasis]]*.
    *   The pathogen then seeds the *renal parenchyma*, leading to descending *pyelonephritis*.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of ascending versus descending fungal urinary tract infection

### Risk Factors

Fungal UTIs are rare in completely healthy individuals. They emerge when specific predisposing factors provide an opportunity for fungal overgrowth.

**Mnemonic for Risk Factors:** **CANDIDA**
*   **C** - *Catheters* (Indwelling urinary catheters)
*   **A** - *Antibiotics* (Prolonged use of broad-spectrum antibacterial drugs eliminates competing flora)
*   **N** - Neoplasms (Cancer patients, especially those on chemotherapy)
*   **D** - *[[Diabetes mellitus]]* (High glucose environment favors fungal growth)
*   **I** - *[[Immunosuppression]]* (*[[AIDS]]*, systemic *[[Topical and Systemic Corticosteroids|corticosteroids]]*, organ transplant recipients)
*   **D** - Debilitated or elderly patients in intensive care units
*   **A** - Altered anatomy/obstruction in the *genitourinary tract*

### Clinical Presentations

| Clinical Syndrome | Description |
| :--- | :--- |
| **Asymptomatic Candiduria** | Presence of *[[Candida Albicans\|Candida]]* in the urine without clinical symptoms. Common in catheterized patients; often resolves upon catheter removal. |
| **Cystitis** | Lower tract infection. Symptoms include *dysuria*, frequency, urgency, and suprapubic pain. |
| **Pyelonephritis** | Upper tract infection. Presents with systemic signs like *[[fever]]*, chills, nausea, vomiting, and flank pain/lumbar pain. |

### Laboratory Diagnosis

Accurate diagnosis is essential to differentiate true infection from mere colonization or contamination.

#### 1. Specimen Collection
*   **Midstream urine** collection is standard for cooperative, non-catheterized patients.
*   **Suprapubic aspiration** is the most ideal, sterile method, especially for infants or comatose patients.
*   In catheterized patients, urine must be aspirated directly from the catheter tube (after clamping and disinfecting), **never** from the collection bag.

#### 2. Direct Microscopy
*   **Wet Mount / Potassium Hydroxide (KOH) Preparation:** Addition of 10% *[[KOH Mount|potassium hydroxide]]* dissolves host cells and background debris, making fungal elements distinctly visible.
*   **Gram stain:** *Candida albicans* appears as *gram-positive budding yeast cells* (4–6 µm) often accompanied by *pseudohyphae* and *pus cells* (*[[Functions of Blood|leukocytes]]*). 

#### 3. Culture Methods
*   **Blood agar:** Forms opaque, cream-colored, pasty colonies.
*   **Sabouraud dextrose agar (SDA):** The standard fungal medium. The low pH (5.0) inhibits bacterial growth while allowing robust fungal colony formation.
*   **MacConkey agar:** Though primarily for *gram-negative bacteria*, some *Candida species* may appear as tiny pale colonies.

#### 4. Specific Identification Tests

| Test | Application | Result |
| :--- | :--- | :--- |
| **Germ tube test** | Differentiates *Candida albicans* from other *Candida species* | **Positive:** Shows short, non-septate germ tubes extending from the yeast cell. |
| **Chrom agar** | Rapid speciation based on colony color | *Candida albicans* appears light green/blue, other species show distinct colors. |

### Treatment and Management

Treatment depends on the severity of the infection, the presence of an indwelling catheter, and the specific fungal species identified.

*   **Catheter Management:** The first and most crucial step in asymptomatic or mild *catheter-associated UTI* is the removal or replacement of the *urinary catheter*.
*   **Pharmacotherapy:**
    *   **First-line therapy:** Oral or intravenous *[[Fluconazole]]* is the drug of choice for susceptible *Candida albicans* UTIs.
    *   **Alternative therapy:** *[[Amphotericin B]]* is used for severe, disseminated *systemic candidiasis* or infections resistant to azoles.
    *   **[[Echinocandins]]:** Drugs like *[[caspofungin]]* or *[[micafungin]]* may be considered for invasive disease.
*   **Resistance Alert:** Both *Candida glabrata* and *Candida krusei* exhibit intrinsic resistance to *[[azoles]]* (*fluconazole*) and are often refractory to standard treatments.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
