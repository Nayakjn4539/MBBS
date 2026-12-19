---
status: pending
tags: []
subject: Pathology
topic: Gram-Positive Bacterial Infections
up: 279
---

# Nocardial Infections

**Nocardial infections** are caused by **Nocardia species**, which are important **gram-positive bacteria** known to cause localized and disseminated diseases, particularly in immunocompromised individuals. The two most clinically significant species discussed are **Nocardia asteroides** (typically pulmonary/systemic) and **Nocardia brasiliensis** (typically cutaneous).

#### Microbiology and Morphology of the Organism
*   **Gram Stain:** Under the microscope, **Nocardia spp.** appear as **slender gram-positive organisms** arranged in characteristic **branching filaments**.
*   **Beaded Appearance:** Irregular dye uptake during staining gives the filaments a distinct **beaded appearance**.
*   **Acid-Fastness:** *Nocardia* is weakly acid-fast. It stains positive with **modified acid-fast stains** (such as the **Fite-Faraco stain**). 
    *   *Exam Note:* This weakly acid-fast property is the key distinguishing feature from **Actinomyces species**, which also form gram-positive branching filaments but are entirely non-acid-fast.

> [!warning] Diagram Alert
> Microscopic view comparing Nocardia and Actinomyces. Left side showing Nocardia as slender, branching, beaded Gram-positive filaments that are positive on Fite-Faraco stain. Right side showing Actinomyces as branching filaments negative for acid-fast stains.

#### Pathologic Tissue Reaction
Unlike many other organisms that cause chronic infections (such as *Mycobacterium tuberculosis*), the host tissue reaction to *Nocardia* has distinct histopathological characteristics:
1.  **Suppurative response**: The primary inflammatory reaction is purulent (neutrophil-rich).
2.  **Central liquefaction**: The lesions frequently undergo liquefactive necrosis to form an **abscess**.
3.  **Surrounding Tissue:** The central necrotic area is surrounded by **granulation tissue** and **[[fibrosis]]**.
4.  **Absence of Granulomas:** *Crucial pathologic feature* — despite being a chronic bacterial infection, **granulomas** do *not* form in nocardial infections.

#### Clinical Manifestations and Organ Involvement

**1. Pulmonary Infection**
*   Often the primary site of infection, typically caused by **Nocardia asteroides**.
*   Presents as an opportunistic lung infection (e.g., in immunocompromised hosts).
*   Causes a suppurative bronchopneumonia that can progress to extensive tissue necrosis and abscess formation.

**2. Central Nervous System (CNS) Involvement**
*   *Nocardia* exhibits a strong tropism for neural tissue, often spreading hematogenously from the lungs.
*   The lesions are highly **indolent** and cause varying **neurologic deficits**, strictly dependent on the anatomic site of the brain lesions.
*   Presents morphologically as a **[[brain abscess]]**.

**3. Cutaneous and Subcutaneous Infection**
*   Primarily caused by **Nocardia brasiliensis**.
*   **Transmission:** Occurs following direct skin injuries contaminated with **soil**.
*   **Pathological Manifestations:**
    *   **[[Cellulitis]]**: Acute spreading inflammation of the deep dermis and subcutaneous tissues.
    *   **Lymphocutaneous disease**: Nodular lesions extending along the lymphatic drainage pathway.
    *   **Actinomycetoma**: A chronic, localized, progressively destructive infection forming indurated nodules that eventually break down to form **chronic draining fistulae** (sinus tracts discharging pus).

#### Differentiating Nocardia vs. Actinomyces
A common exam scenario requires distinguishing between these two filamentous bacteria.

| Feature | **[[Nocardia]]** | **Actinomyces** |
| :--- | :--- | :--- |
| **Gram Stain** | Positive (branching filaments) | Positive (branching filaments) |
| **Acid-Fast Stain** | Positive (Weakly acid-fast / Fite-Faraco stain) | Negative |
| **Appearance** | Beaded appearance | Solid, continuous filaments |
| **Tissue Reaction** | Suppurative response (Abscesses, NO granulomas) | Suppurative with sulfur granules |
| **Common Origin** | Exogenous (soil contamination, inhalation) | Endogenous (normal oral/GI flora) |

#### Mnemonic for Nocardial Infections
**"NOCARDIA"**
*   **N** - **Neurologic deficits** (CNS abscesses)
*   **O** - **Opportunistic** (affects immunocompromised)
*   **C** - **[[Vitamin A#Cutaneous Lesions|Cutaneous lesions]]** (*N. brasiliensis* causes cellulitis/mycetoma)
*   **A** - **Acid-fast** (weakly, uses **Fite-Faraco stain**)
*   **R** - **Respiratory infection** (primary pulmonary site)
*   **D** - **Draining fistulae** (seen in actinomycetoma)
*   **I** - **Inflammatory suppurative response** (with NO granulomas)
*   **A** - **Appearance is beaded** and branching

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
