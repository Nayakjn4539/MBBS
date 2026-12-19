---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1483
---

# Olfactory Epithelium

### Location and Characteristics
* The olfactory epithelium is a specialized yellowish-pigmented portion of the nasal mucosa located in the roof of the [[nasal cavity]] near the nasal septum.
* It covers a surface area of approximately 10 cm² in humans.
* It is the unique location in the body where the [[Examination of the Newborn#Nervous System|nervous system]] is in closest proximity to the external environment.
* It houses the [[chemoreceptors]] necessary for olfaction (the sense of smell).

### Cellular Composition
The olfactory epithelium is primarily composed of three distinct cell types,:

#### 1. Olfactory Sensory Neurons (Receptor Cells)
* **Type:** These are true bipolar neurons.
* **Function:** They are directly responsible for olfactory transduction.
* **Structure:** 
  * Each cell possesses a short, thick dendrite that projects into the nasal cavity.
  * The dendrite terminates in a knob containing 6 to 12 cilia that protrude outward into the overlying mucus layer.
  * The cilia contain highly diverse odorant receptors, which function as G-protein-coupled receptors.
  * The unmyelinated axons of these neurons gather into bundles to form the olfactory nerve (Cranial Nerve I).
* **Pathway:** The axons pierce and pass through the cribriform plate of the ethmoid bone to enter the [[olfactory bulb]].
* **Regeneration:** Unlike most neurons in the central nervous system, olfactory sensory neurons are continuously regenerated throughout life. 

#### 2. Supporting Cells (Sustentacular Cells)
* **Function:** These cells provide structural support and secrete the mucus that coats the nasal epithelium.
* **Role of Mucus:** The secreted mucus layer establishes the appropriate molecular and ionic environment required for odor detection. 
* **Mechanism:** Odor-producing molecules (odorants) dissolve in this mucus before binding to the receptors. The mucus also contains odorant-binding proteins that assist in capturing and transporting the chemical particles to the cilia.

#### 3. Basal Stem Cells
* **Location:** These cells reside at the base of the olfactory epithelium.
* **Function:** They act as progenitor cells.
* **Regeneration:** They undergo active mitosis to generate new olfactory sensory neurons, replacing those that undergo natural cell death or are damaged by exposure to the external environment.

> [!warning] Diagram Alert
> cross section of the olfactory epithelium showing bipolar olfactory sensory neurons with ciliated dendrites in mucus alongside supporting cells and basal stem cells all resting above the cribriform plate

### The Vomeronasal Organ
* **Location:** A separate patch of olfactory mucus membrane located along the nasal septum, which is especially prominent in rodents and other mammals.
* **Function:** It is specifically specialized for the perception of pheromones.
* **Receptors:** Contains approximately 100 structurally distinct G-protein-coupled odorant receptors.
* **Pathway:** Vomeronasal sensory neurons project directly to the [[Olfactory Bulb#Accessory Olfactory Bulb|accessory olfactory bulb]], which relays signals to the [[amygdala]] and Adrenal Gland to regulate reproductive and ingestive behaviors.

### Mnemonic
To easily remember the three primary cell types found in the olfactory epithelium, use the mnemonic **SOB**:
* **S**upporting (sustentacular) cells
* **O**lfactory sensory neurons
* **B**asal stem cells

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
