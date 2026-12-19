---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1140
---
# Meissner Corpuscles

Meissner corpuscles are highly sensitive, specialized cutaneous [[mechanoreceptors]] primarily responsible for detecting light touch, low-frequency vibration, and the movement of objects across the skin. 

#### **Location and Anatomical Distribution**
*   **Primary Locations:** Exclusively found in glabrous skin (non-hairy skin). They are particularly abundant in areas requiring highly developed spatial localization and tactile discrimination, such as the **fingertips** and **lips**.
*   **Microscopic Anatomy:** They are positioned superficially, located just beneath the epidermis within the dermal papillae (bordering the edges of the papillary ridges).
*   **Structure:** They consist of an elongated, connective tissue-encapsulated nerve ending. Inside the capsule, there are multiple branching terminal nerve filaments.

> [!warning] Diagram Alert
> Cross-section of glabrous skin highlighting the superficial location of Meissner corpuscles within the dermal papillae just below the epidermis

#### **Receptor Properties and Physiology**
*   **Receptor Type:** They are **rapidly adapting receptors** (classified physiologically as FA1 afferents or Fast Adapting type 1). 
*   **Adaptation Mechanism:** They adapt in a fraction of a second after stimulation. The physical capsule of the Meissner corpuscle acts as a mechanical filter that eliminates slowly changing or steady (static) stimuli, rendering the nerve ending selectively sensitive *only* to dynamic or changing mechanical stimuli.
*   **Receptive Field:** They possess **very small receptive fields**, which makes them exceptionally accurate at pinpointing the exact spatial location of a stimulus.
*   **Sensitivity:** Their sensitivity is remarkably high. Microneurography studies demonstrate that a single action potential (spike) from an FA1 afferent originating in the finger can be consciously perceived by the brain.

#### **Sensory Modalities Detected**
Because of their rapid adaptation and superficial location, Meissner corpuscles excel at encoding:
1.  **Movement:** Detecting the movement or slipping of objects over the surface of the skin (critical for grip control).
2.  **Vibration:** Detecting **low-frequency vibration** (slow vibrations) and fluttering sensations.
3.  **Light Touch:** Selective activation translates to tingling and vibratory tactile sensations.

#### **Neural Conduction Pathway**
*   **Fiber Type:** Signals are transmitted via large, myelinated Type Aβ nerve fibers.
*   **Conduction Velocity:** High transmission velocities ranging from **30 to 70 m/sec**, ensuring rapid delivery of tactile information to the [[central nervous system]].

---
**Mnemonic for Meissner Corpuscles:**
**M**eissner’s detects **M**otion, **M**inute details (fine touch), and operates in **M**yelin-coated (Aβ) fibers in **M**acaque/Man's hairless skin.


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
