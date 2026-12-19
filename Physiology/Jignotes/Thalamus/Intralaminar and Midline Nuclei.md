---
status: pending
tags: []
subject: Physiology
topic: Thalamus
up: 1193
---

# Intralaminar and Midline Nuclei

### Intralaminar Nuclei and Midline Nuclei

The **intralaminar nuclei** and **midline nuclei** are part of the **non-specific nuclei** group of the thalamus. Unlike specific relay nuclei that project to discrete cortical areas, these nuclei project diffusely to widespread regions of the brain, playing a broad regulatory role. 

#### 1. Nuclei Included
*   **Intralaminar Nuclei**: Located within the internal medullary lamina of the thalamus. Key nuclei include the **centromedian nucleus (CM)** and the **central lateral nucleus**. 
*   **Midline Nuclei**: Small cell groups located near the midline of the thalamus.

#### 2. Connections
These nuclei serve as major integration and relay centers, connecting lower brainstem structures with the cerebral cortex and [[basal ganglia]].

**Afferent Inputs (Receives from):**
*   **Reticular Formation**: Major input source; these nuclei receive fibers from the ascending reticular activating system.
*   **Paleospinothalamic Tract** and **[[Spinoreticular Tract]]**: Carry slow, chronic pain signals to these thalamic regions.
*   **Basal Ganglia**: Specifically receives inputs from the striatum.
*   **Hypothalamus** and other **thalamic nuclei**.

**Efferent Outputs (Projects to):**
*   **Cerebral Cortex**: Project diffusely to wide areas of the neocortex.
*   **Basal Ganglia**: Send significant projections back to the basal ganglia.
*   **[[Limbic System]]** and other parts of the thalamus.

> [!warning] Diagram Alert
> Flowchart demonstrating the inputs (reticular formation, paleospinothalamic tract) and diffuse cortical outputs of the intralaminar and midline nuclei

#### 3. Functional Significance
Because they lack precise somatotopic organization and project diffusely, their functions are related to global brain states rather than specific sensory discrimination.

*   **Arousal and Wakefulness:** As an integral part of the [[reticular activating system]] (RAS), they relay activating signals from the brainstem to the cortex, maintaining the alert and awake state.
*   **Selective Attention:** Activation of these nuclei is associated with shifting from a relaxed, awake state to engaging in an attention-demanding task. For example, projections from the central lateral nucleus to the [[primary somatosensory cortex]] (S-I) are involved in local cortical arousal and selective attention.
*   **Pain Perception:** By receiving slow-chronic pain signals via the paleospinothalamic tract and projecting diffusely to the cortex and limbic system, they contribute significantly to the motivational-affective (suffering) and emotional aspects of pain, rather than the precise localization of the painful stimulus.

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
