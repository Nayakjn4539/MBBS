---
status: pending
tags: []
subject: Physiology
topic: Hearing Defects And Hearing Tests
up: 1477
---

# Conductive Deafness

**Conductive deafness** (also known as [[Auditory Ossicles#Conduction Deafness|conduction deafness]]) is a type of hearing loss caused by the impairment of the physical structures of the [[external ear]] or [[middle ear]] that normally conduct sound waves to the [[cochlea]] (the [[inner ear]]). Because the transmission mechanism is impeded, this condition impacts the conduction of all sound frequencies.

#### Etiology and Pathophysiology

The impairment of sound transmission can occur at multiple levels of the auditory apparatus.

**1. External Ear Causes:**
*   Obstruction of the external auditory canal by wax (cerumen) or a foreign body.

**2. Middle Ear and [[Tympanic Membrane]] Causes:**
*   **Tympanic membrane defects:** Thickening of the tympanic membrane resulting from repeated middle ear infections, or perforation due to [[Hospital Infection Control|infection]] or trauma.
*   **Inflammation/Infection:** [[Acute otitis media]] and [[Otitis Media#Chronic Otitis Media|chronic otitis media]], or accumulation of fluid in the middle ear.
*   **Eustachian tube dysfunction:** Eustachian tube obstruction causes absorption of air from the [[middle ear cavity]] by the lining mucosa. This results in negative intratympanic pressure, leading to a retracted tympanic membrane.
*   **Ossicular chain defects:** Immobility, destruction, or loss of continuity of the [[auditory ossicles]] (malleus, incus, and stapes) due to repeated infections (causing adhesions) or bony ankylosis.
*   **[[Otosclerosis]]:** A hereditary condition where the stapes becomes "frozen" or fixed to the oval window in an abnormally rigid manner due to bone overgrowth, leading to a severe loss of vibrating capacity.

**Mnemonic for Causes of Conductive Deafness: CONDUCT**
*   **C** - **C**erumen (wax) impaction
*   **O** - **O**titis media / **O**tosclerosis
*   **N** - **N**egative middle ear pressure (Eustachian tube obstruction)
*   **D** - **D**amage to ossicles / Discontinuity
*   **U** - **U**nwanted foreign bodies
*   **C** - **C**anal blockage
*   **T** - **T**ympanic membrane perforation or thickening

#### Clinical Evaluation and Hearing Tests

[[Conductive hearing loss]] must be distinguished from [[sensorineural deafness]] (which results from damage to the cochlea or cochlear nerve). Examination typically begins with checking the external ear and tympanic membrane for wax, foreign bodies, or infection. 

> [!warning] Diagram Alert
> Flowchart demonstrating the differentiation of conductive versus sensorineural hearing loss using Rinne and Weber tuning fork tests

**1. [[Sensorineural Hearing Loss#Tuning Fork Tests|Tuning Fork Tests]]**
The use of 256 Hz or 512 Hz tuning forks provides a simple clinical differentiation between conductive and sensorineural defects.

| Test | Method | Normal Findings | Findings in Conductive Deafness (One Ear) |
| :--- | :--- | :--- | :--- |
| **Weber test** | Base of vibrating tuning fork is placed on the vertex of the skull (or middle of forehead). | Sound is heard equally on both sides (not localized to one ear). | Sound lateralizes (is louder) in the **diseased ear**. This occurs because the masking effect of environmental noise is absent on the diseased side, making bone-conducted vibrations more prominent. |
| **Rinne test** | Base of vibrating fork placed on the mastoid process until sound dies out, then held in air next to the external auditory meatus. | Sound is heard again in the air (Air conduction > Bone conduction). | Vibrations in air are **not heard** after bone conduction ends (Bone conduction > Air conduction) due to a damaged conduction mechanism. |

**2. [[Audiometry]]**
*   **[[Audiometry#Pure Tone Audiometry|Pure tone audiometry]]** allows objective measurement of the defect.
*   In a patient with middle ear sclerosis (a type of conduction deafness), the audiogram demonstrates that **bone conduction is essentially normal**, but **air conduction is greatly depressed** at all frequencies.
*   The gap between air and bone thresholds (the air-bone gap) is the hallmark of conductive loss. It is often more pronounced at lower frequencies.

#### Management and Treatment

Treatment depends entirely on the underlying cause:
*   **Medical / Conservative:** Removal of wax or [[Trauma to external ear#Foreign Bodies|foreign bodies]] from the external canal. Antibiotics are prescribed for acute middle ear infections. 
*   **Surgical:** In conditions like otosclerosis (ankylosis of the stapes), patients can regain near-normal hearing through surgical intervention. The fixed stapes is removed and replaced with a minute Teflon or metal prosthesis that bypasses the defect and transmits sound directly from the incus to the oval window.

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
