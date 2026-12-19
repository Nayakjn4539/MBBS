---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1142
---

# Ruffini Endings

### Ruffini Endings (Ruffini Corpuscles)

**Overview**
Ruffini endings are a specialized type of [[mechanoreceptors]] located within the somatosensory system. They are primarily responsible for detecting skin stretch, sustained pressure, and continuous mechanical deformation. 

**Anatomical Location and Structure**
*   **Location:** Situated deep within the dermis and underlying connective tissue of both glabrous (hairless) and hairy skin.
*   **Structure:** Classified as expanded endings, they are encapsulated, spindle-shaped structural receptors.
*   **Receptive Field:** Because of their deep location, they possess large receptive fields, making them sensitive to stimuli applied over a wide cutaneous territory.

**Innervation and Physiology**
*   **Afferent Fibers:** Innervated by large, myelinated Aβ sensory afferents.
*   **Unit Classification:** They function as Slowly Adapting type 2 (SA2) afferents.
*   **Adaptation:** As slowly adapting receptors, they continue to fire [[Action Potential|action potentials]] as long as the mechanical stimulus is maintained, avoiding rapid fatigue. This makes them crucial for providing continuous feedback to the [[central nervous system]].

**Primary Functions and Modalities**
*   **Skin Stretch:** Highly sensitive to the stretching of the skin. This provides critical kinesthetic feedback regarding finger position and movement.
*   **Sustained Pressure:** Detects steady, continuous pressure applied to the skin.
*   **Vibration:** Responsive to slow vibration.
*   **Motor Control:** By sensing the stretch of the skin during object manipulation, they play a vital role in adjusting grip strength and preventing the slippage of held objects.

> [!warning] Diagram Alert
> Cross-section of the skin showing the location of Ruffini endings deep in the dermis alongside other mechanoreceptors like Pacinian and Meissner corpuscles

**Comparison of Cutaneous Mechanoreceptors**

| Receptor Type | Afferent Type | Adaptation Rate | Receptive Field | Primary Stimulus |
| :--- | :--- | :--- | :--- | :--- |
| **Ruffini endings** | SA2 | Slow | Large / Deep | Skin stretch, sustained pressure |
| **[[Merkel cells]]** | SA1 | Slow | Small / Superficial | Steady pressure, texture, edges |
| **[[Pacinian corpuscles]]** | FA2 | Rapid | Large / Deep | Fast vibration, deep pressure |
| **[[Meissner corpuscles]]** | FA1 | Rapid | Small / Superficial | Tapping, slow vibration, flutter |

*(Note: SA = Slowly Adapting; FA = Fast Adapting)*

**Mnemonic**
To remember the function and adaptation of Ruffini endings:
**"RUFFini is for RUFF (Rough) STRETCHing."**
*   **S**tretch
*   **A**dapts
*   **S**lowly (SA2)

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
