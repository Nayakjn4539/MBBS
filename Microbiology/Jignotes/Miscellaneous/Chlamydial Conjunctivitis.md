---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 608
---

# Chlamydial Conjunctivitis

**Etiology**
The primary causative agent is [[Chlamydia trachomatis]], an obligate intracellular bacterium that acts as an energy parasite by depending on the host cell for ATP. It possesses a unique biphasic life cycle involving an infectious, extracellular Elementary body and a metabolically active, replicating intracellular Reticulate body. 

**Classification of Chlamydial Eye Infections**
Based on the specific serotypes of Chlamydia trachomatis, ocular infections manifest in two major clinical forms:
1. **[[Trachoma]]**: Caused by serotypes A, B, Ba, and C.
2. **[[Chlamydial Conjunctivitis#Inclusion Conjunctivitis|Inclusion conjunctivitis]]**: Caused by serotypes D-K.

---

### Trachoma (Chronic Keratoconjunctivitis)
Trachoma is a severe, chronic keratoconjunctivitis and is one of the leading infectious causes of preventable blindness globally. 

*   **Causative Serotypes:** A, B, Ba, and C.
*   **Transmission:**
    *   Direct person-to-person contact via respiratory droplets or contaminated hands touching the eyes.
    *   Contact with contaminated fomites, such as shared towels or clothing.
    *   Mechanical vectors, particularly flies.
*   **Pathogenesis and Clinical Features:**
    *   Persistent or repeated infections over several years provoke an intense inflammatory response.
    *   **Cicatrization**: Progressive scarring of the conjunctiva, often occurring at the sclera-conjunctiva junction (limbal scarring).
    *   **Entropion**: Inward turning of the eyelids caused by the structural distortion from tissue scarring.
    *   **Trichiasis**: The eyelashes turn inward and constantly rub against the corneal surface, leading to severe physical trauma.
    *   **Pannus formation**: Invasion of the cornea by new blood vessels.
    *   **Blindness**: The repeated friction and inflammation eventually produce permanent corneal opacities and vision loss.

> **Mnemonic for Trachoma Serotypes:**
> **A**, **B**, **C** causes **A**lmost **B**lindness **C**ompletely.

---

### Inclusion Conjunctivitis
Primarily caused by the genital serotypes of Chlamydia trachomatis (Serotypes D-K), presenting as an acute, purulent conjunctivitis.

#### 1. Neonatal Inclusion Conjunctivitis ([[Ophthalmia neonatorum]])
*   **Transmission:** Acquired by the neonate during passage through the infected birth canal of a mother with a chlamydial infection. Over 50% of infants exposed this way will contract symptomatic infection.
*   **Clinical Presentation:** 
    *   Presents as an acute, purulent conjunctivitis appearing days to weeks after birth.
    *   Usually heals without permanent eye damage if treated with appropriate antimicrobial therapy, but if left untreated, it leads to permanent conjunctival and corneal scarring.
*   **Complications:** Approximately 10% of infected neonates will subsequently develop chlamydial pneumonia (infant pneumonia syndrome).

#### 2. Adult Inclusion Conjunctivitis
*   **Transmission:** Typically results from autoinoculation from infected genital secretions to the eyes, or through intimate sexual contact. It is heavily associated with underlying nongonococcal urethritis or cervicitis.
*   **Clinical Presentation:** Presents as a unilateral or bilateral purulent discharge with an acute follicular conjunctivitis.

> **Mnemonic for Inclusion Conjunctivitis Serotypes:**
> **D** to **K** -> **D**elivered **K**ids (affects neonates delivered through the birth canal) and **D**own to **K**nees (genital serotypes).

---

### Laboratory Diagnosis
Because chlamydiae are obligate intracellular pathogens, specimens must contain viable host epithelial cells and not merely purulent exudate.

*   **Specimen Collection:**
    *   Conjunctival swab: Requires firm scraping or swabbing of the affected site.
    *   *Trachoma*: Scraping optimally taken from the upper conjunctiva.
    *   *Ophthalmia neonatorum*: Scraping optimally taken from the lower conjunctiva.
*   **Direct Microscopy & Staining:**
    *   **Direct immunofluorescence (DIF):** Uses fluorescently conjugated monoclonal antibodies to detect elementary bodies or inclusion bodies directly in clinical smears.
    *   **Iodine Staining:** Specifically stains the unique glycogen-rich matrix of the [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]] found in Chlamydia trachomatis infections.
    *   **Giemsa/Macchiavello/Castaneda Stains:** Can be used to visualize typical intracytoplasmic inclusions.
*   **Pathognomonic Findings:** Visualization of characteristic Halberstaedter-Prowazek bodies (H-P bodies) within the cytoplasm of infected conjunctival epithelial cells.
*   **Molecular Methods:** Nucleic acid amplification tests (NAAT), such as PCR, are currently the diagnostic assays of choice due to their superior sensitivity and specificity.

> [!warning] Diagram Alert
> flowchart showing the biphasic life cycle of chlamydia trachomatis differentiating the infectious elementary body attaching to and entering the host cell, preventing phagolysosomal fusion, reorganizing into the metabolically active reticulate body, replicating via binary fission, condensing back into elementary bodies, and lysing the cell

---

### Treatment and Prevention
Treatment relies on antibiotics capable of intracellular penetration to reach the replicating reticulate bodies.

| Patient Population | First-Line Treatment | Alternative/Adjunctive Therapy |
| :--- | :--- | :--- |
| **Adults (Trachoma & Inclusion Conjunctivitis)** | [[Azithromycin]] (1 g single oral dose) | [[Doxycycline]], [[Antibacterials that Cause misreading of m-RNA\|Tetracycline]], or [[Ofloxacin]] (for 7 days) |
| **Neonates & Children** | [[Erythromycin]] (systemic) | Topical ocular preparations containing Erythromycin for neonatal prophylaxis |
| **Pregnant Women** | Erythromycin or Azithromycin | Tetracycline derivatives are contraindicated due to effects on fetal bones and teeth |

*   **Partner Management:** In cases of adult inclusion conjunctivitis, all sexual partners must be evaluated and treated concurrently to prevent reinfection, as it is intrinsically linked to an underlying sexually transmitted infection.
*   **Prophylaxis:** Routine prophylactic application of topical Erythromycin in the eyes of newborns immediately after delivery provides moderately effective prevention of Ophthalmia neonatorum.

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
