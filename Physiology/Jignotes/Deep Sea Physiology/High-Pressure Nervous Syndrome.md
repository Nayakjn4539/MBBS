---
status: pending
tags: []
subject: Physiology
topic: Deep Sea Physiology
up: 582
---

# High-Pressure Nervous Syndrome

*Important Note: The provided sources identify High-Pressure Nervous Syndrome as a specific hazard of deep sea diving and an effect of increased barometric pressure. However, the detailed pathophysiology, clinical presentation, and management strategies outlined below contain information from outside of the given sources. You may want to independently verify this external information.*

### High-Pressure Nervous Syndrome (HPNS)

**Definition**
High-Pressure Nervous Syndrome (HPNS) is a complex physiological and neurological disorder that manifests in commercial divers and deep sea explorers descending to extreme depths (typically beyond 150 meters or 500 feet). It specifically occurs when breathing a helium-oxygen mixture (heliox) under extreme hyperbaric conditions. 

**Pathophysiology**
The exact mechanisms underlying HPNS relate to the physical impact of immense hydrostatic pressure on the [[central nervous system]].
*   **Membrane Compression:** Extreme ambient pressure causes a physical compression of the lipid bilayer in neuronal membranes.
*   **Ion Channel Alteration:** The physical distortion of the membrane alters the conformational state and function of transmembrane proteins, including voltage-gated ion channels and neurotransmitter receptors.
*   **Neuronal Hyperexcitability:** Unlike [[nitrogen narcosis]], which acts as a depressant, the structural membrane changes in HPNS lead to generalized neuronal hyperexcitability and disrupted synaptic transmission.

> [!warning] Diagram Alert
> flowchart illustrating the pathophysiology of high-pressure nervous syndrome progressing from environmental hydrostatic pressure to neuronal membrane compression and subsequent neuronal hyperexcitability

**Clinical Features**
Symptoms of HPNS correlate directly with the depth and the rapid rate of descent. 

| Symptom Category | Specific Clinical Manifestations |
| :--- | :--- |
| **Motor Abnormalities** | - Severe intention tremors (primarily involving hands and upper extremities)<br>- [[Myoclonus]] and muscle fasciculations<br>- Ataxia and loss of fine motor coordination |
| **Cognitive & Sensory** | - Profound somnolence and fatigue<br>- Dizziness, nausea, and vomiting<br>- Decreased cognitive performance and spatial disorientation |
| **Neurological/EEG** | - Increase in slow-wave activity ([[theta waves]] and [[delta waves]])<br>- Decrease in fast-wave activity ([[alpha waves]] and [[beta waves]]) |

**Prevention and Management**
Managing HPNS revolves around modifying diving protocols and altering the breathing gas composition.
*   **Controlled Descent Rates:** Slowing the rate of descent allows time for central nervous system adaptation and significantly delays the onset and severity of symptoms.
*   **Staged Compression:** Utilizing planned holding stops at specific depth intervals during descent.
*   **Trimix Breathing Gas:** Adding a small, calculated percentage of a narcotic gas, such as nitrogen, to the standard helium-oxygen mixture to create Trimix. The mild narcotic effect of nitrogen acts as a central depressant, successfully counteracting the pressure-induced hyperexcitability of HPNS.

**Mnemonic: "T-MAC'S EEG"**
To easily recall the core clinical features of HPNS:
*   **T**remors (Intention)
*   **M**yoclonus
*   **A**taxia
*   **C**ognitive decline
*   **S**omnolence
*   **EEG** changes (↑ Theta/Delta, ↓ Alpha/Beta)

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
