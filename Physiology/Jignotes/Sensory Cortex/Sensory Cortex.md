---
status: pending
tags: []
subject: Physiology
topic: Sensory Cortex
up: 1199
---
# Sensory Cortex

### Divisions of the Sensory Cortex
The somatosensory cortex comprises specific areas of the cerebral cortex responsible for processing somatic sensory information. These areas receive third-order neuronal projections from ascending sensory pathways via the [[thalamus]]. 

#### 1. Primary Somatosensory Area I (SI)
*   **Location:** Located in the postcentral gyrus of the parietal lobe, extending into the posterior bank and floor of the central sulcus.
*   **Brodmann's Areas:** Comprises Brodmann's area 3, 1, and 2.
    *   **Area 3b:** Responds mainly to cutaneous stimulation (from rapidly adapting [[mechanoreceptors]]).
    *   **Area 3a:** Responds mainly to deep stimulation (from slowly adapting mechanoreceptors and proprioceptors).
    *   **Area 1:** Responds to both cutaneous and deep stimulation.
    *   **Area 2:** Responds primarily to deep stimulation, especially from joints.
*   **Function:** Highly structured localization of body parts. It receives input directly from the [[ventral posterolateral nucleus]] (VPL) and [[ventral posteromedial nucleus]] (VPM) of the thalamus.

#### 2. Primary Somatosensory Area II (SII)
*   **Location:** Located in the superior bank of the lateral sulcus (also known as the Sylvian fissure). 
*   **Function:** Has a lower degree of topographic localization compared to SI. Roughly, the face is represented anteriorly, arms centrally, and legs posteriorly.
*   **Dependency:** Receives bilateral sensory input from the brainstem and secondary projections from SI. Its function heavily relies on intact projections from Primary Somatosensory Area I.

#### 3. Somatosensory Association Cortex
*   **Location:** Located in the posterior parietal lobe behind SI, corresponding to Brodmann's area 5 and 7.
*   **Function:** Integrates and deciphers the deeper meanings of sensory information. It receives inputs from SI, SII, the thalamus, and the visual and auditory cortices to process complex spatiotemporal relationships and body image.

---

### Topographic Organization: The Sensory Homunculus
> [!warning] Diagram Alert
> A drawing of the sensory homunculus mapping body parts on a coronal section of the postcentral gyrus

The entire body is spatially mapped on the somatosensory cortex, creating a representation known as the [[sensory homunculus]].
*   **Contralateral Representation:** The left side of the body is represented on the right hemisphere, and vice versa.
*   **Inverted Mapping:** The body is represented upside down. The lower extremity (leg and foot) is mapped on the medial surface of the cerebral hemisphere (within the longitudinal fissure), while the upper extremity, face, and head are mapped on the dorsolateral surface.
*   **Disproportionate Representation:** The cortical area devoted to a body part is directly proportional to its functional importance and the density of its sensory receptors, *not* its physical size.
    *   **Large representation:** Lips, face, thumbs, and fingers (areas requiring high tactile acuity and skilled activities).
    *   **Small representation:** Trunk and back.

---

### Columnar Organization of the Sensory Cortex
Neurons in the somatosensory cortex are arranged in vertical columns, each a fraction of a millimeter in diameter and containing thousands of neurons.
*   Each cortical column acts as a single functional unit processing a specific sensory modality.
*   Adjacent columns process different modalities for the same body region. For example, one column may process signals from stretch receptors, while the immediate adjacent column processes signals from superficial touch receptors.

---

### Layers of the Somatosensory Cortex
The neocortex contains six distinct histological layers, numbered from the pial surface inward.

**Mnemonic to remember the 6 layers:** **M**ary **E**ats **E**ggs **I**n **I**ndia **M**onthly
(*Molecular, External granular, External pyramidal, Internal granular, Internal pyramidal, Multiform*)

| Layer Number | Name | Function & Connections |
| :--- | :--- | :--- |
| **Layer I** | [[Molecular layer]] | Receives diffuse, nonspecific input from lower brain centers that regulate overall cortical excitability. |
| **Layer II** | External granular layer | Sends axons to related portions of the cerebral cortex on the opposite hemisphere via the [[corpus callosum]]. |
| **Layer III** | External pyramidal layer | Similar to Layer II; contributes to interhemispheric and intrahemispheric communication. |
| **Layer IV** | Internal granular layer | The major receiving layer. Incoming sensory signals from the specific sensory nuclei of the thalamus terminate primarily here first before spreading outward. |
| **Layer V** | Internal pyramidal layer | Contains large pyramidal cells. Sends major descending output signals to deeper nervous system structures (e.g., [[basal ganglia]], brainstem, and spinal cord). |
| **Layer VI** | Multiform layer (or Polymorphic) | Sends tremendous numbers of efferent axons back to the thalamus, providing regulatory feedback to control incoming sensory signals. |

---

### Applied Physiology: Sensory Abnormalities & Lesions

#### Lesions of Primary Somatosensory Area I (SI)
Bilateral excision or widespread destruction of SI leads to profound sensory deficits, specifically affecting the discriminative aspects of sensation:
1.  **Loss of fine touch and vibration:** Inability to localize exactly where a stimulus is applied on the body.
2.  **Loss of pressure judgment:** Inability to judge critical degrees of pressure applied to the body.
3.  **Loss of weight judgment:** Inability to estimate the weight of objects.
4.  **Astereognosis:** The inability to recognize the shape, form, or texture of objects by feeling them (e.g., unable to identify a key in the pocket by touch alone).
5.  **Agraphesthesia:** Inability to recognize letters or numbers drawn on the skin.
*Note:* Crude pain and temperature sensations often return after SI lesions because these are partially processed by the thalamus and lower brain centers, though the ability to precisely localize the pain is lost.

#### Lesions of Somatosensory Association Areas (Areas 5 & 7)
Destruction of the [[posterior parietal cortex]] results in complex perceptual deficits rather than basic sensory loss:
*   **Amorphosynthesis (Hemispatial Neglect Syndrome):** The patient completely loses the ability to recognize the complex form of their own body on the contralateral side. They may forget the contralateral side exists, neglecting to dress, wash, or use that side of the body. They will also ignore objects located in their contralateral visual and tactile fields.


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
