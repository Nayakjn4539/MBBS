---
status: pending
tags: []
subject: Physiology
topic: Vestibular Apparatus
up: 1312
---

# Crista Ampullaris

### Location and Anatomy
The Crista Ampullaris is the specialized sensory organ of rotation located within the [[inner ear]]. 
* It is situated in the ampulla, which is the focal, dilated base of each semicircular canal within the vestibular apparatus.
* Because the human body operates in 3D space, there are three [[semicircular canals]] (horizontal, superior/anterior, and posterior) oriented at right angles to one another. Each contains its own Crista Ampullaris to detect angular acceleration and deceleration in its respective plane.

> [!warning] Diagram Alert
> schematic of the crista ampullaris showing hair cells embedded in the cupula within the ampulla of the semicircular canal

### Structural Components
The Crista Ampullaris consists of a distinct epithelial layer and an overlying gelatinous matrix:
* **Hair Cells**: The primary mechanoreceptors of the vestibular apparatus. They are strictly organized and possess minute hair-like projections extending from their apical surfaces.
* **Stereocilia**: Multiple graded, stiff microvilli projecting upward from the hair cells. 
* **Kinocilium**: A single, tallest, true cilium located at one distinct edge of each hair cell. 
* **Cupula**: A gelatinous, dome-shaped surface coating that spans the entire lumen of the ampulla. The stereocilia and kinocilium are physically embedded directly within this gelatinous mass. 
* **Supporting Cells**: Sustentacular cells that secrete the glycoprotein matrix for the cupula and provide metabolic support to the sensory hair cells.

### Mechanism of Action (Sensory Transduction)
The transduction of mechanical movement into electrical signals follows a strict directional axis:

1. **Fluid Inertia**: When the head undergoes rotational movement, the bony semicircular canal moves with it. However, the fluid inside, known as endolymph, lags behind due to inertia.
2. **Deflection of the Cupula**: The lagging endolymph exerts hydrostatic pressure against the cupula, causing it to bend in the direction opposite to the head rotation.
3. **Receptor Activation**:
   * **Depolarization**: Bending of the stereocilia *towards* the kinocilium stretches the tip links, pulling open mechanically-gated cation channels. This allows an influx of potassium ($K^+$) from the endolymph, causing depolarization of the hair cells. 
   * **Hyperpolarization**: Bending of the stereocilia *away from* the kinocilium slackens the tip links, closing the resting channels and causing hyperpolarization.
4. **Nerve Firing**: Depolarization opens voltage-gated calcium channels at the base of the cell, leading to the exocytosis of neurotransmitters (e.g., glutamate). This stimulates action potentials in the afferent fibers of the vestibular nerve (a branch of the vestibulocochlear nerve, CN VIII).

*Mnemonic for Crista Ampullaris function:*
Remember **CARS**:
**C**rista **A**mpullaris detects **R**otational **S**pin (Angular acceleration).

### Physiological Functions
* **Maintenance of Equilibrium and Posture**: The sensory input from the Crista Ampullaris is dynamically integrated in the vestibular nuclei and [[cerebellum]] to regulate antigravity muscles and maintain spatial orientation during body rotation.
* **Vestibulo-ocular Reflex (VOR)**: The Crista Ampullaris sends signals directly to the [[extraocular muscles]] (via the medial longitudinal fasciculus) to produce compensatory eye movements. This ensures visual fixation on a target while the head is turning.

### Clinical Correlates & Dysfunctions
Pathology or excessive stimulation of the vestibular apparatus leads to pronounced sensory and motor deficits:

| Pathology/Sign | Physiological Basis |
| :--- | :--- |
| **[[Vertigo]]** | The cardinal symptom of vestibular dysfunction. Described as a false sensation of spinning or movement, often due to mismatched signaling from a diseased Crista Ampullaris or disrupted endolymph dynamics. |
| **[[Nystagmus]]** | An involuntary, rhythmical, oscillatory movement of the eyes. **Postrotatory nystagmus** occurs after spinning stops, as the endolymph momentum continues to push the cupula, sending false rotation signals to the vestibulo-ocular reflex pathways. |
| **[[Motion Sickness]]** | Triggered by sensory conflict (e.g., visual input indicates stationary status while the Crista Ampullaris and [[macula]] signal motion). Results in autonomic symptoms like nausea and vomiting. |
| **Vestibular Disequilibrium** | Severe loss of balance and postural stability, occasionally manifesting even at rest when unilateral damage creates a severe imbalance in resting firing rates between the paired semicircular canals. |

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
