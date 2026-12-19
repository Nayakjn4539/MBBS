---
status: pending
tags: []
subject: Physiology
topic: Vestibular Apparatus
up: 1310
---

# Saccule

The saccule is a vital sensory structure located within the [[inner ear]]. Along with the [[utricle]], it constitutes the [[otolith organs]] of the vestibular apparatus, which are responsible for maintaining static equilibrium and detecting linear acceleration.

#### Anatomical Location and Structure
*   **Location:** Situated within the bony labyrinth of the temporal bone, specifically inside the vestibule. 
*   **Sensory Epithelium:** The specialized sensory area inside the saccule is called the macula sacculi (or macula of the saccule).
*   **Orientation:** The macula sacculi is oriented strictly in the **vertical plane** when the head is in a normal upright position. 

> [!warning] Diagram Alert
> Detailed anatomical illustration of the inner ear highlighting the saccule, utricle, and semicircular canals

#### Microscopic Anatomy of the Macula Sacculi
The [[macula]] is composed of specialized receptor cells and supporting structures:
1.  **Hair Cells:** The primary mechanoreceptors of the vestibular system. Each hair cell contains:
    *   **Stereocilia:** Numerous actin-rich, microvilli-like projections of varying heights.
    *   **Kinocilium:** A single, true, motile cilium that is the tallest structure on the apical surface of the hair cell.
2.  **Supporting Cells:** Epithelial cells that surround and nourish the hair cells.
3.  **Otolithic Membrane:** A gelatinous glycoprotein layer that overlies the hair cells. The tips of the stereocilia and the kinocilium are firmly embedded within this layer.
4.  **Otoliths (or Otoconia):** Tiny, heavy crystals of [[calcium carbonate]] ($CaCO_3$) that stud the surface of the otolithic membrane, giving it significant mass and inertia.

> [!warning] Diagram Alert
> Microscopic cross-section of the macula sacculi showing hair cells, supporting cells, the gelatinous otolithic membrane, and the calcium carbonate otoliths

#### Mechanism of Action (Sensory Transduction)
The primary function of the saccule is to detect **vertical linear acceleration** and **head tilt** relative to gravity (e.g., riding in an elevator, jumping, or standing up from a seated position).

*   **Inertial Lag:** Because the otolithic membrane is weighted down by heavy otoliths, it has a higher specific gravity than the surrounding endolymph. When the head accelerates vertically, the relatively heavy membrane lags behind the actual movement of the head due to inertia.
*   **Shearing Force:** This lag creates a shearing force that bends the stereocilia of the hair cells.
*   **Depolarization (Excitation):** If the stereocilia are bent *toward* the taller kinocilium, mechanical tension opens ion channels (primarily potassium channels from the K+-rich endolymph). This causes an influx of positive ions, leading to **depolarization** of the cell. This triggers the release of excitatory neurotransmitters (like glutamate) at the base of the cell, increasing the firing rate of the vestibular nerve fibers.
*   **Hyperpolarization (Inhibition):** If the stereocilia are bent *away* from the kinocilium, the mechanosensitive channels close, leading to **hyperpolarization** and a decreased firing rate of the afferent nerve.

#### Comparison of the Otolith Organs

| Feature | Saccule | Utricle |
| :--- | :--- | :--- |
| **Macular Orientation** | Vertical plane | Horizontal plane |
| **Primary Detection** | Vertical linear acceleration (e.g., riding an elevator) | Horizontal linear acceleration (e.g., riding in a car) |
| **Sensitivity to Gravity** | Sensitive to vertical head tilt | Sensitive to horizontal head tilt |
| **Innervation** | Inferior division of the vestibulocochlear nerve | Superior division of the vestibulocochlear nerve |

> **Mnemonic to Remember Otolith Organ Function:**
> *   **S**accule = **S**kydiving, **S**quatting, or **S**tanding up (Detects **Vertical** movements).
> *   **U**tricle = **U**ber driving (Detects **Horizontal** movements like a car).

#### Applied Physiology and Clinical Significance
*   **[[Motion Sickness]]:** Overstimulation or conflicting sensory inputs between the saccule, utricle, visual pathways, and proprioceptors can trigger excessive firing to the vestibular nuclei and the vomiting center in the brainstem, causing nausea and [[vertigo]].
*   **Benign Paroxysmal Positional Vertigo (BPPV):** Occurs when the otoliths (calcium carbonate crystals) dislodge from the macula of the utricle or saccule and migrate into the [[semicircular canals]] (most commonly the posterior canal). This causes abnormal fluid displacement during head movement, leading to severe, short-lasting episodes of vertigo.
*   **Labyrinthitis and [[Meniere's disease]]:** Pathologies affecting the fluid volume (endolymphatic hydrops) or causing inflammation in the inner ear can directly compromise the sensory transduction in the saccule, resulting in dizziness, [[sensorineural hearing loss]], and [[tinnitus]].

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
