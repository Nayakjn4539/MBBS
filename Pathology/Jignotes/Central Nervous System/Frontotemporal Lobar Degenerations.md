---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1054
---

# Frontotemporal Lobar Degenerations


### Overview
Pick disease represents the classic, prototypical subtype of Frontotemporal Lobar Degeneration. It is a localized degenerative disease of the brain that primarily affects the frontal cortex and temporal cortex. 

> [!warning] Diagram Alert
> Gross pathology of the human brain showing severe, asymmetrical "knife-edge" atrophy of the frontal and temporal poles, contrasting with normal-appearing parietal and occipital lobes, alongside a microscopic view of a neuron containing a round Pick body

### Anatomical Distribution
The disease is characterized by a highly specific pattern of cerebral atrophy:
*   **Affected Regions:** Degeneration is distinctly seen in the frontal cortex and temporal cortex.
*   **Spared Regions:** The disease classically spares the parietal lobe and the occipital lobe.

### Microscopic Pathology
The histopathological hallmark of Pick disease is the presence of specific intraneuronal inclusions:
*   **Pick bodies:** These are characteristically *round aggregates* of tau protein.
*   **Location:** Found within the neurons of the affected cortex.

*Note: The following detailed histopathological and molecular information regarding FTLD classification extends beyond the provided sources and should be independently verified by the student.*
*   *Macroscopic Features:* The extreme cortical thinning seen in the frontal and temporal lobes is classically referred to as "knife-edge atrophy."
*   *Microscopic Features:* In addition to Pick bodies, there is typically profound neuronal loss, marked gliosis, and the presence of swollen, ballooned neurons known as Pick cells.
*   *Molecular Subtypes:* Frontotemporal Lobar Degeneration is broadly divided into FTLD-Tau (which includes Pick disease, characterized by 3R tau isoforms) and FTLD-TDP (characterized by ubiquitinated TDP-43 inclusions). 

### Clinical Features
The clinical progression of the disease directly reflects the specific lobar involvement:
1.  **Early Symptoms:** Because the frontal and temporal lobes govern personality, behavior, and language processing, prominent **behavioral symptoms** and **language symptoms** arise early in the disease course.
2.  **Late Symptoms:** While memory and spatial skills may initially remain intact, the condition eventually progresses to a severe, global [[Vascular Dementia|dementia]].

*Note: The following clinical elaboration extends beyond the provided sources and should be independently verified.*
*   *Behavioral Variant FTD (bvFTD):* Characterized by early alterations in personality, severe disinhibition, apathy, loss of empathy, and hyperoral behavior (e.g., binge eating). Memory is relatively preserved in the early stages, which is a key distinguishing factor from [[Alzheimer's Disease|Alzheimer disease]].
*   *Primary Progressive Aphasia (PPA):* Patients present with early, progressive language deficits (e.g., non-fluent halting speech, or profound loss of word meaning) before broader cognitive decline occurs.

### Summary Table: Pick Disease vs. Spared Regions

| Feature | Affected Regions | Spared Regions |
| :--- | :--- | :--- |
| **Brain Lobes** | Frontal cortex, Temporal cortex | Parietal lobe, Occipital lobe |
| **Clinical Manifestations** | Early behavioral and language deficits | Visuospatial and sensory functions (typically preserved early in the course) |
| **Microscopic Findings** | Round aggregates of tau protein (Pick bodies) within cortical neurons | Normal cortical architecture |

### Mnemonic
To easily recall the core features of Pick disease, use the mnemonic **PICK**:
*   **P** - **P**ersonality and behavioral symptoms arise early.
*   **I** - **I**nvolves the frontal cortex and temporal cortex.
*   **C** - **C**ortical neurons contain round aggregates of tau protein.
*   **K** - **K**eeps the parietal lobe and occipital lobe spared.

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
