---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1141
---

# Merkel Cells

### Classification and Structure
Merkel cells (or Merkel's discs) are highly specialized sensory receptors classified as **expanded tip [[mechanoreceptors]]**. They are categorized functionally as **slowly adapting type I (SA1) mechanoreceptors**. 

*   **Grouping:** They are frequently grouped together into a specialized receptor organ known as a **touch dome** (or Iggo dome receptor), which projects upward against the underside of the epithelium to create an extremely sensitive receptor. 
*   **Innervation:** An entire cluster of Merkel's discs is innervated by a single, large, myelinated **type Aβ nerve fiber** (A-beta fiber), which allows for rapid signal transmission to the [[central nervous system]].

> [!warning] Diagram Alert
> Cross-section of the skin highlighting the superficial location of Merkel's discs clustered into a touch dome within the basal epidermis, synapsing with a myelinated A-beta nerve fiber

### Location
*   **Skin Layers:** They are superficially located in the **basal epidermis**.
*   **Distribution:** They are found in both **glabrous skin** (hairless skin, such as the fingertips and lips) and **hairy skin**. In hairy parts of the body, they represent the primary expanded tip receptors.

### Physiological Function & Sensory Coding
Merkel cells are critical for encoding specific aspects of somatosensory neurotransmission, particularly fine tactile discrimination.

*   **Sustained Pressure & Continuous Touch:** Unlike rapidly adapting receptors that only detect changes, Merkel cells transmit an initially strong (but partially adapting) signal followed by a persistent, weaker signal that adapts very slowly. This steady-state signaling allows the brain to perceive continuous touch and sustained pressure of objects resting against the skin.
*   **Precise Localization:** Because they are small and oriented superficially to detect downward pressing stimuli, they possess very **small [[receptive fields]]**. This provides the highest degree of spatial acuity and precise tactile localization, making them extremely sensitive to pressure applied by a small probe.
*   **Texture Perception:** Together with Meissner's corpuscles, they play a vital role in determining the texture of objects and edges.

### Summary of Merkel Cell Characteristics

| Feature | Description |
| :--- | :--- |
| **Receptor Category** | Mechanoreceptor (Expanded tip ending) |
| **Adaptation Speed** | Slowly adapting receptor (SA1) |
| **Anatomical Location** | Basal epidermis of both glabrous and hairy skin |
| **Afferent Nerve Fiber** | Large, myelinated type Aβ nerve fiber |
| **Primary Sensation** | Sustained pressure, continuous touch, and texture |
| **Receptive Field** | Small and highly localized |

### Mnemonic
To easily remember the key features of Merkel cells, use the mnemonic **MERKEL**:
*   **M** - **Mechanoreceptor** / **Myelinated** Aβ nerve fiber
*   **E** - **[[Epidermis]]** (Found in the basal layer)
*   **R** - **Receptive field** is very small (precise localization)
*   **K** - **Kontinuous** touch and sustained pressure (Slowly adapting)
*   **E** - **Expanded** tip endings / **Edges** 
*   **L** - **Localization** and texture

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
