---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Respiration
up: 565
---

# Peripheral Chemoreceptors

### Anatomy and Location of Peripheral Chemoreceptors

Peripheral chemoreceptors are specialized sensory receptors located outside the central nervous system that monitor the chemical composition of arterial blood to regulate respiration. They are primarily found in two anatomical locations:

*   **Carotid body (Carotid bodies):** Located bilaterally at the bifurcation of the common carotid arteries.
*   **Aortic bodies:** Located along the arch of aorta and its major branches.

| Chemoreceptor Location | Afferent Nerve | Central Relay Station |
| :--- | :--- | :--- |
| **Carotid body** | [[Glossopharyngeal nerve]] (CN IX) via the carotid sinus nerve | Nucleus tractus solitarius (NTS) in the medulla |
| **Aortic bodies** | Vagus nerve (CN X) via the aortic nerve | Nucleus tractus solitarius (NTS) in the medulla |

*Mnemonic:* **C-NINE, A-TEN** 
**C**arotid body uses cranial nerve **NINE** (IX). **A**ortic body uses cranial nerve **TEN** (X).

### Histology and Cellular Structure

The carotid body and aortic bodies consist of highly vascularized, glandular-like tissue. They are primarily composed of two distinct cell types:

1.  **Type I Cells (Glomus cells):** These are the actual chemoreceptor cells. They contain abundant [[mitochondria]], [[endoplasmic reticulum]], and dense-core secretory vesicles filled with neurotransmitters (such as [[Dopamine Precursor - Levodopa\|dopamine]], [[Adenosine Triphosphate|ATP]], and [[acetylcholine]]). 
2.  **Type II Cells (Sustentacular cells):** These are glia-like supporting cells that surround and support the glomus cells.

> [!warning] Diagram Alert
> structure of the carotid body showing type I glomus cells containing secretory vesicles, surrounded by type II sustentacular cells and synapses with afferent nerve fibers

### Stimuli for Activation

Peripheral chemoreceptors are stimulated by three main changes in arterial blood chemistry:

1.  **Decreased arterial PO2 ([[Hypoxia]]):** This is the most potent and primary stimulus for peripheral chemoreceptors. They are the *only* receptors in the body that respond to oxygen deficiency.
    *   The response is not linear. Firing rates increase sharply and dramatically when arterial PO2 falls below **60 mmHg**. 
2.  **Increased arterial PCO2 ([[Hypercapnia]]):** While [[central chemoreceptors]] are much more sensitive to CO2, peripheral chemoreceptors respond to CO2 changes up to 5 times more rapidly, making them important for rapid adjustments (e.g., at the onset of exercise).
3.  **Increased H+ concentration ([[Acidosis]] / Decreased pH):** Peripheral chemoreceptors are directly stimulated by a drop in blood pH, which is crucial for the respiratory compensation of [[metabolic acidosis]] (e.g., [[diabetic ketoacidosis]] leading to [[Kussmaul breathing]]).

### Mechanism of Action (Transduction of Hypoxia)

When arterial PO2 drops (especially < 60 mmHg), the glomus cells undergo a specific sequence of electrophysiological events to signal the respiratory center:

1.  **Receptor Activation:** Hypoxia inhibits O2-sensitive **potassium channels** on the membrane of the glomus cells.
2.  **Decreased K+ Efflux:** Potassium gets trapped inside the cell, causing the resting membrane potential to become less negative.
3.  **Cell Depolarization:** The accumulation of positive charge depolarizes the cell membrane.
4.  **Ca2+ Influx:** Depolarization triggers the opening of voltage-gated **L-type calcium channels**.
5.  **Exocytosis:** The influx of Ca2+ causes the fusion of secretory vesicles with the cell membrane, releasing neurotransmitters (primarily dopamine and ATP) into the synaptic cleft.
6.  **Nerve Stimulation:** The neurotransmitters bind to receptors on the adjacent sensory nerve endings (CN IX or CN X), generating action potentials.
7.  **Increased Ventilation:** Signals travel to the [[dorsal respiratory group]] (DRG) in the medulla, which increases the rate and depth of pulmonary ventilation to restore normal blood gas levels.

> [!warning] Diagram Alert
> sequence of cellular events in a glomus cell exposed to hypoxia, detailing potassium channel closure, depolarization, calcium influx, and neurotransmitter release

### Unique Blood Flow and Clinical Significance

The carotid body has an extraordinarily high blood flow relative to its size (about 2000 mL/100 g of tissue/min). This immense perfusion means the metabolic needs of the glomus cells are met entirely by **dissolved O2** in the plasma, rather than O2 bound to [[hemoglobin]].

**Clinical Implications:**
*   **[[Anemic Hypoxia]] and [[Carbon Monoxide Poisoning]]:** In these conditions, the total *oxygen content* is severely decreased, but the *arterial PO2* (dissolved oxygen) remains normal. Because the peripheral chemoreceptors sense dissolved PO2, they **are not strongly stimulated** by anemia or CO poisoning. 
*   **[[Histotoxic Hypoxia]] ([[Cyanide Poisoning]]):** Cyanide blocks tissue O2 utilization (inhibits cytochrome c oxidase). This acts as a powerful stimulus to the peripheral chemoreceptors because the cells themselves become chemically "hypoxic", leading to rapid hyperventilation.
*   **Response to Drugs:** Peripheral chemoreceptors can also be directly stimulated by sufficient doses of [[nicotine]] and lobeline.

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
