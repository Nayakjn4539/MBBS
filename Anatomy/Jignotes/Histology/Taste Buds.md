---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 117
---

# Taste Buds

### General Features and Location

Taste buds are specialized neurosensory epithelial structures responsible for the perception of taste (gustation). 

*   **Shape and Appearance:** They are pale-staining, oval or onion-like structures that span the entire thickness of the covering epithelium.
*   **Dimensions:** Approximately 50–80 µm in length and 30–50 µm in width. 
*   **Locations:** 
    *   Fungiform papillae (mainly near the tip and margins of the tongue).
    *   Circumvallate papillae (dome-shaped papillae just anterior to the sulcus terminalis).
    *   Foliate papillae (parallel ridges on the lateral margins of the tongue; rudimentary in humans).
    *   Mucosa of the [[soft palate]], [[oropharynx]], and [[epiglottis]].
    *   *Note:* Filiform papillae are the most numerous papillae on the tongue but do **not** contain taste buds.

> [!warning] Diagram Alert
> Histological section of a circumvallate papilla showing barrel-shaped taste buds embedded within the stratified squamous epithelium of the trench wall

### Microscopic Structure

On routine **H&E staining**, a taste bud appears as a barrel-shaped or flask-shaped pale cluster of cells standing out against the darker surrounding [[stratified squamous epithelium]]. 

*   **Gustatory pore (Taste Pore):** A small opening on the apical surface of the epithelium where the apical ends of the taste cells converge. Fluids and dissolved food molecules (tastants) enter the taste bud through this pore.
*   **Basal lamina:** The base of the taste bud rests on the basal lamina, where it is penetrated by afferent sensory nerve fibers.

### Cellular Composition

Histologically, a single taste bud consists of 50 to 100 cells, which are classified into three distinct functional types:

| Cell Type | Morphological Features | Primary Functions & Notes |
| :--- | :--- | :--- |
| **Neuroepithelial cells** (Sensory cells / Gustatory cells) | Elongated cells extending from the basal lamina to the taste pore. Apical surface possesses numerous [[microvilli]] containing odorant-binding proteins and taste receptors. | Synapse basally with afferent sensory processes of cranial nerves. They are the actual taste receptors. **Lifespan:** ~10 days. |
| **Supporting cells** (Sustentacular cells) | Elongated cells extending from the basal lamina to the taste pore. | Provide mechanical and metabolic support to the sensory cells. Secrete amorphous dense material at the taste pore. |
| **Basal cells** (Stem cells) | Small, dark-staining cells located situated near the basal lamina. They do not reach the taste pore. | Multiply and differentiate to continuously replace the short-lived neuroepithelial and supporting cells. |

> [!warning] Diagram Alert
> High magnification structure of a single taste bud showing the arrangement of neuroepithelial cells, supporting cells, basal cells, the apical taste pore with microvilli, and basally entering sensory nerve fibers

### Mechanism of Gustation

Chemicals from food (tastants) dissolve in saliva and bind to receptors on the microvilli of the neuroepithelial cells. This binding generates an action potential.

*   **Receptor Mechanisms:**
    *   **[[G-protein coupled receptors]]:** Activated by bitter, sweet, and delicious (umami) tastants.
    *   **Ion channels:** Activated by sour and salty tastants.

*   **Regional Sensitivity of the Tongue:**
    *   **Tip:** Highly sensitive to sweet.
    *   **Posterolateral margins:** Highly sensitive to salty and sour.
    *   **Circumvallate papillae (Posterior):** Highly sensitive to bitter and delicious (umami).

### Innervation (The Taste Pathway)

The sensory nerve fibers penetrate the basal lamina of the taste bud and synapse directly with the neuroepithelial cells. These fibers transmit special visceral afferent (SVA) signals.

*   **Anterior two-thirds of the tongue (excluding circumvallate papillae):** Innervated by the [[Facial nerve]] (CN VII) via the Chorda tympani branch.
*   **Posterior one-third of the tongue (including circumvallate papillae):** Innervated by the [[Glossopharyngeal nerve]] (CN IX).
*   **Posterior-most tongue and epiglottis:** Innervated by the [[Vagus nerve]] (CN X) via the internal laryngeal nerve.

> **Mnemonic for Taste Innervation:**
> **F**ive **G**ood **V**eggies
> **F**acial (CN VII) -> Anterior 2/3
> **G**lossopharyngeal (CN IX) -> Posterior 1/3
> **V**agus (CN X) -> Epiglottis/Root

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
