---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1174
---

# Paleospinothalamic Pathway

The paleospinothalamic pathway is a phylogenetically older sensory system primarily responsible for transmitting **slow, chronic pain** (also described as aching, burning, or throbbing pain). It mediates the motivational-affective components of pain, including suffering, arousal, and emotional responses. 

#### 1. Afferent Fibers and Neurotransmitters
*   **Nerve Fibers:** Signals are transmitted mainly by peripheral, unmyelinated **type C pain fibers** (conduction velocity of 0.5–2 m/s). It also transmits some signals from lightly myelinated **type Aδ fibers**. 
*   **Neurotransmitters:** Entering type C pain fiber terminals release two primary transmitters in the spinal cord:
    *   **[[Glutamic acid|Glutamate]]:** Acts almost instantaneously and lasts for only a few milliseconds.
    *   **Substance P:** Released much more slowly, building up in concentration over seconds to minutes. It is considered the major neurotransmitter associated with slow-chronic pain and provides the lagging, persistent pain sensation.

#### 2. Spinal Cord Organization
*   **Termination:** Peripheral Sensation Of Pain, Itch And Temperature enter the spinal cord and terminate almost entirely in **laminae II and III of the dorsal horns**, which together form the **[[substantia gelatinosa]]**.
*   **Synaptic Relay:** Most signals pass through one or more short-fiber interneurons within the dorsal horns before synapsing on neurons mainly in **lamina V**.
*   **Crossing Over:** The last neurons in this local series give rise to long axons that cross immediately to the opposite side of the cord through the **[[anterior commissure]]**.
*   **Ascent:** Once crossed, these axons turn upward and ascend to the brain within the **anterolateral pathway** (alongside fast pain fibers).

> [!warning] Diagram Alert
> Flowchart illustrating the paleospinothalamic pathway from type C nerve fiber entry at the dorsal root, relay through the substantia gelatinosa, crossing at the anterior commissure, and ascent via the anterolateral pathway to brain stem termination sites

#### 3. Brain Stem and Thalamic Projections
Unlike the fast pain pathway (which projects primarily to the thalamus), the slow-chronic paleospinothalamic pathway terminates widely throughout the brain stem. Only **10% to 25%** of its fibers pass all the way directly to the [[thalamus]]. 

**Primary Termination Sites in the Brain Stem:**
1.  **Reticular nuclei** (located in the medulla, pons, and mesencephalon).
2.  **Tectal area** (in the mesencephalon, deep to the superior and inferior colliculi).
3.  **Periaqueductal gray region** (surrounding the aqueduct of Sylvius).

**Higher Projections:**
From these lower brain stem areas, multiple short-fiber neurons relay the pain signals further upward into:
*   **Intralaminar nuclei** and **ventrolateral nuclei** of the thalamus.
*   Certain portions of the **Adrenal Gland** and other basal brain regions.

#### 4. Functional Characteristics of Slow Pain
*   **Poor Localization:** Because of its diffuse, multisynaptic, and non-specific projection to the brain stem and thalamus, slow pain is poorly localized compared to fast pain.
*   **Arousal and Wakefulness:** Due to its substantial projections into the **reticular formation**, slow pain signals strongly stimulate the reticular activating system, which effectively keeps a person awake and alert during painful episodes.
*   **Emotional and Autonomic Responses:** Connections from the thalamus to the **[[limbic system]]** evoke the unpleasant emotional and motivational-affective experiences of pain (suffering). Simultaneously, its **hypothalamic connections** mediate associated autonomic responses (such as sweating, nausea, or changes in blood pressure).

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
