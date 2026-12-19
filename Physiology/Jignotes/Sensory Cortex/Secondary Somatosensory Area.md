---
status: pending
tags: []
subject: Physiology
topic: Sensory Cortex
up: 1201
---

# Secondary Somatosensory Area

### Secondary Somatosensory Area (SII)

The Secondary Somatosensory Area (often abbreviated as **SII**) is a smaller and less prominent sensory receiving area compared to Somatosensory Area I (SI), but it plays an essential role in the higher-order processing and integration of sensory information within the cerebral cortex.

#### Anatomical Location
*   **Primary Position:** SII is located in the wall of the Sylvian fissure (specifically on the superior bank of the lateral sulcus).
*   **Relative to SI:** It lies slightly lateral, ventral, and rostral to the region representing the tongue and face in Somatosensory Area I.

> [!warning] Diagram Alert
> A lateral view of the cerebral hemisphere showing the location of Somatosensory Area I along the postcentral gyrus and Somatosensory Area II positioned inferiorly along the superior bank of the lateral sulcus/Sylvian fissure.

#### Topographical Representation
Unlike the highly detailed and discrete point-to-point localization seen in the sensory homunculus of SI, the **degree of localization in SII is poor**. However, a rough topographical map does exist:
1.  **Face:** Represented **anteriorly**.
2.  **Arms:** Represented **centrally**.
3.  **Legs:** Represented **posteriorly**.

> **Mnemonic:** To remember the somatotopic layout of SII from front to back, think **FAL**l into the lateral sulcus:
> **F**ace (Anterior)
> **A**rms (Central)
> **L**egs (Posterior)

#### Afferent Inputs and Connections
The function of the Secondary Somatosensory Area relies heavily on multiple inputs, making it an important integration center:
*   **Brain stem signals:** Signals enter SII directly from the brain stem, transmitting sensory information upward from *both sides* (bilateral) of the body.
*   **Projections from SI:** SII receives massive secondary projections from Somatosensory Area I. These intra-cortical connections are absolutely required for the proper function of SII. 
*   **Cross-modal inputs:** SII also receives sensory input from other sensory modalities, notably from visual areas and auditory areas, allowing it to participate in complex multi-sensory integration.

#### Functional Dependency and Ablation Effects
*   **Dependency on SI:** The physiological function of SII is highly dependent on intact projections from SI. If SI is damaged or removed, the normal functional responses in SII are severely blunted or lost.
*   **Ablation of SII:** Conversely, surgical removal or destructive lesions of the Secondary Somatosensory Area have **no apparent effect** on the firing responses of neurons located in Somatosensory Area I. Thus, while SII depends on SI, SI acts independently of SII.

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
