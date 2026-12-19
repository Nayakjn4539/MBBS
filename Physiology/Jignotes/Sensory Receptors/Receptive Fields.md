---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1145
---

# Receptive Fields

### Definition and Core Concepts
The receptive field of a sensory neuron is defined as the specific physical region or area that, when stimulated, alters the electrical activity and firing rate of that specific neuron. 
*   **Encoding of Location:** The location of a sensory stimulus is encoded by the spatial distribution of the specific population of receptors that are activated. 
*   **Peripheral vs. Central Receptive Fields:** A primary sensory receptor in the periphery has a discrete excitatory receptive field corresponding to a small area of tissue (e.g., skin indentation). In contrast, a neuron in the [[central nervous system]] (CNS) typically has a much larger receptive field because it receives convergent inputs from multiple peripheral sensory receptors. Thus, the receptive field of a CNS neuron is the aggregate sum of the receptive fields of all the sensory receptors that synapse upon it.

> [!warning] Diagram Alert
> Schematic diagram comparing small and large receptive fields on the skin surface, illustrating how multiple peripheral neurons converge onto a single central nervous system neuron

### Cutaneous Mechanoreceptors and Field Size
The size of a receptive field is largely determined by the depth and structural orientation of the sensory receptor within the skin. 

*   **Small Receptive Fields (Superficial):** [[Meissner corpuscles]] (FA1) and [[Merkel cells]] (SA1) are located very superficially in the basal epidermis or just below it. Because of this superficial location, they possess small receptive fields, which provides the most precise localization of touch and pressure applied by a small probe. 
*   **Large Receptive Fields (Deep):** [[Pacinian corpuscles]] (FA2) and [[Ruffini endings]] (SA2) are situated deeper within the dermis and subcutaneous connective tissue. Because they are deeper, they are sensitive to mechanical stimuli applied over a much larger territory, resulting in large receptive fields.
*   **Hair Units:** Naked nerve endings wrapping around hair follicles constitute hair units, which have large, ovoid, or irregularly shaped receptive fields capable of detecting the movement of even a single hair over a broad area.

> **Mnemonic:** **M**eissner and **M**erkel have **M**iniature (small) receptive fields, while **P**acinian and **R**uffini are **P**rofoundly **R**oomy (large).

### Nociception and Central Receptive Fields
Receptive fields are not limited to tactile sensations; they are also critical for pain and temperature integration.
*   **Peripheral Pain Fields:** A single pain fiber arborizes into hundreds of free nerve endings, creating a receptive field that can be up to 5 centimeters in diameter. The density of these nerve endings is greatest in the center of the field and diminishes toward the periphery. A pinprick in the center of this field elicits a much greater degree of stimulation than one at the periphery, serving as a primary example of [[spatial summation]].
*   **Spinothalamic Tract Cells:** Neurons of the spinothalamic tract can have highly complex receptive fields. Some possess wide-dynamic range cells that receive convergent excitatory inputs from various types of cutaneous receptors. They also frequently possess inhibitory receptive fields that are extremely large, sometimes encompassing most of the body and face, which allows for the phenomenon of autoinhibition of pain.
*   **Spinoreticular Tract Neurons:** These neurons often feature very large, and sometimes bilateral, receptive fields that respond primarily to noxious stimuli.
*   **Thalamic Nuclei:** Cells within the intralaminar nuclei of the [[thalamus]] possess large, somatic receptive fields that are strongly modulated by the individual's level of arousal and attention. 

### Clinical Application: Two-Point Discrimination
The size of cutaneous receptive fields directly dictates tactile acuity, which is measured clinically using the two-point discrimination threshold test.
*   **Mechanism:** Two points of a caliper are simultaneously applied to the skin. The two-point discrimination threshold is the minimum distance between the two points that the patient can perceive as two distinct stimuli.
*   **Physiological Basis:** If the distance between the two caliper points is less than the threshold, both points fall within the receptive field of a single sensory neuron and are therefore perceived as only one single point of contact. 
*   **Regional Variations:** The threshold varies drastically depending on the density and field size of the receptors in a given body region. 
    *   **Fingertips:** High density of receptors with very small receptive fields yields a threshold of approximately 2 mm (crucial for reading Braille, where dots are separated by 2.5 mm).
    *   **Back:** Low density of receptors with large receptive fields yields a much larger threshold, requiring stimuli to be separated by at least 65 mm to be distinguished as two points.
*   **Clinical Utility:** This test is an excellent bedside tool to evaluate the structural integrity of the dorsal column-medial lemniscus pathway, which is the central neural pathway responsible for transmitting fine touch and proprioception.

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
