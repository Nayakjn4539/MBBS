---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 108
---

# Olfactory Mucosa

### Macroscopic Features and Location
The olfactory mucosa is a specialized sensory area located in the posterosuperior aspect of the [[nasal cavity]].
*   **Surface Area:** It covers approximately 5 to 10 cm² in humans. 
*   **Extent:** It blankets the roof of the nasal cavity, the superior nasal concha, the sphenoethmoidal recess, and the corresponding upper one-third of the [[nasal septum]].
*   **Appearance:** It has a distinct yellowish-brown color in a fresh state, which contrasts sharply with the pinkish appearance of the surrounding vascular [[respiratory mucosa]]. This color is primarily due to the presence of lipofuscin pigment within its cells and glands.

### Histological Architecture
The olfactory mucosa is composed of two primary layers: a superficial pseudostratified columnar epithelium and an underlying supportive lamina propria.

> [!warning] Diagram Alert
> Histological section of the olfactory mucosa showing the pseudostratified epithelium, cell types (olfactory, sustentacular, basal), and underlying lamina propria with Bowman's glands

#### 1. Olfactory Epithelium
Unlike the respiratory tract, the [[olfactory epithelium]] is a very tall, specialized pseudostratified columnar epithelium that entirely lacks [[goblet cells]]. It consists of four distinct cell types:

*   **[[Olfactory Receptor Cells]] (Bipolar Neurons):**
    *   These are modified bipolar neurons that span the thickness of the epithelium and act as the primary olfactory receptors.
    *   *Apical Pole:* Extends to the mucosal surface and dilates to form a bulbous swelling known as the olfactory vesicle (or olfactory knob). From this vesicle, multiple nonmotile cilia project into the surface fluid layer. These cilia possess specialized odorant-binding proteins that capture dissolved odorant molecules to generate an action potential.
    *   *Basal Pole:* Narrows to form unmyelinated axons that group together to form the [[olfactory nerve]] (Cranial Nerve I). 
    *   *Clinical Fact:* These are among the only neurons in the human body that constantly regenerate throughout adult life.
*   **Sustentacular Cells (Supporting Cells):**
    *   These are tall, cylindrical columnar cells equipped with numerous apical [[microvilli]].
    *   Their oval nuclei are typically located in the apical portion of the epithelium.
    *   The [[cytoplasm]] contains abundant lipofuscin granules, which impart the characteristic yellowish-brown pigment to the mucosa.
    *   **Function:** They provide physical, metabolic, and electrical support/insulation to the adjacent olfactory receptor cells.
*   **Basal Cells**:
    *   Small, rounded or conical cells that rest directly on the basal lamina and never reach the luminal surface. 
    *   They are classified structurally into globose and horizontal basal cells.
    *   **Function:** They serve as active stem cells that undergo continuous mitosis to replace both dead olfactory cells and sustentacular cells.
*   **Brush Cells**:
    *   Sparse columnar cells that possess short, blunt microvilli on their apical surfaces.
    *   **Function:** They form synaptic contacts with terminal sensory fibers of the [[trigeminal nerve]] (Cranial Nerve V) and mediate general sensation (e.g., touch, cold, or chemical irritation within the nasal cavity).

#### 2. Lamina Propria
The lamina propria lies deep to the basal lamina and consists of a highly vascular, loose connective tissue stroma. Its key components include:

*   **Bowman's Glands (Olfactory Glands):**
    *   These are branched tubuloalveolar [[serous glands]] specifically located within the olfactory lamina propria.
    *   They secrete a watery serous fluid via narrow intraepithelial ducts directly onto the mucosal surface.
    *   **Function:** The fluid acts as a solvent to trap and dissolve airborne odorant molecules so they can interact with the cilia of the olfactory receptor cells. It also continuously "washes" the surface to clear away old odorants, allowing the detection of new smells.
*   **Fila Olfactoria (Nerve Bundles):**
    *   Bundles of unmyelinated axons from the olfactory receptor cells course through the lamina propria. 
    *   They are uniquely ensheathed by specialized glial cells (olfactory ensheathing cells) as they travel upward to pierce the cribriform plate of the [[ethmoid bone]].
*   **Vasculature and Lymphatics:** Contains a rich network of [[blood vessels]] and lymphatic capillaries.

### Comparison Table: Olfactory vs. Respiratory Mucosa

| Feature | Olfactory Mucosa | Respiratory Mucosa |
| :--- | :--- | :--- |
| **Gross Appearance** | Yellowish-brown | Pinkish-red |
| **Epithelium Type** | Pseudostratified columnar epithelium | Ciliated pseudostratified columnar epithelium |
| **Goblet Cells** | Absent | Abundantly present |
| **Specific Glands** | Bowman's glands (Purely serous glands) | Mixed seromucous glands |
| **Cilia Function** | Nonmotile; contain odorant-binding proteins | Motile; propel mucus (mucociliary escalator) |
| **Primary Nerve Supply** | Olfactory nerve (CN I) for smell | Trigeminal nerve (CN V) for general sensation |

### Mnemonic to Remember Cell Types
To remember the key cells in the Olfactory Epithelium, think of who is the **B.O.S.S.** of smell:
*   **B** - Basal cells (Stem cells)
*   **O** - Olfactory receptor cells (Bipolar neurons)
*   **S** - Sustentacular cells (Supporting cells)
*   **S** - Sensory Brush cells (Trigeminal innervation)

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
