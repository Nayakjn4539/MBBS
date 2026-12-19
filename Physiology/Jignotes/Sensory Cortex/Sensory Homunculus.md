---
status: pending
tags: []
subject: Physiology
topic: Sensory Cortex
up: 1204
---

# Sensory Homunculus

The sensory homunculus (Latin for "little man") is a highly organized, distorted topographic map of the human body represented within the [[primary somatosensory cortex]] (SI) of the brain. This map illustrates how various sensory inputs from the body are spatially routed to the cerebral cortex for processing.

#### Location
*   **Gyrus:** It is located on the postcentral gyrus of the parietal lobe.
*   **Brodmann's Areas:** The map primarily spans across Brodmann's areas 3 (3a and 3b), 1, and 2. The entire body is represented twice in the primary somatosensory cortex, once in area 3b and again in area 1. 

#### Key Characteristics

**1. Disproportionate Representation**
The amount of cortical area dedicated to a specific body part is strictly proportional to the density of its [[sensory receptors]] and the complexity of its usage, not to its actual physical size.
*   **Large Cortical Areas:** The face, lips, jaw, and hand (especially the thumb and digits) possess massive representations. This is because these regions are involved in highly skilled, intricate activities (like speech and fine object manipulation) and contain a vast number of cutaneous receptors.
*   **Small Cortical Areas:** The trunk and back occupy a very small cortical receiving area because they have a much lower receptor density and are not utilized for fine sensory discrimination.

**2. Inverted Orientation**
The body is represented in an upside-down (inverted) manner along the postcentral gyrus. 
*   The head and face are located at the lowest part of the gyrus (inferolateral aspect).
*   The legs, feet, and toes are hung over the top edge of the hemisphere, extending onto the medial surface within the longitudinal fissure.

> [!warning] Diagram Alert
> coronal section of the postcentral gyrus showing the sensory homunculus mapping different body parts

#### Topographic Organization (Medial to Lateral)

The spatial arrangement of the sensory homunculus moving from the medial aspect of the cerebral hemisphere down to the lateral aspect is highly specific:

| Cortical Surface Location | Body Parts Represented | Clinical Significance (Vascular Territory) |
| :--- | :--- | :--- |
| **Medial Surface** (within longitudinal fissure) | Genitals, toes, foot, leg | Supplied by the Anterior Cerebral Artery (ACA). Lesions here cause contralateral lower limb sensory loss. |
| **Superior-Dorsolateral Surface** | Hip, trunk, neck, shoulder | Watershed area / Middle Cerebral Artery (MCA). |
| **Mid-Dorsolateral Surface** | Arm, elbow, forearm, wrist, hand, fingers, thumb | Supplied by the MCA. Hand and thumb have a massive representation. |
| **Inferolateral Surface** | Eye, nose, face, lips, jaw, [[tongue]], [[pharynx]], intra-abdominal organs | Supplied by the MCA. Lesions cause contralateral facial sensory loss. |

> **Mnemonic:**
> To remember the general order of the homunculus from medial to lateral (inside the fissure to the outside edge), use **L**et's **T**ouch **A** **F**ace:
> **L**egs → **T**runk → **A**rms → **F**ace

#### Organization within Cortical Columns
Within the sensory homunculus, neurons are structurally arranged in vertical cortical columns that run perpendicular to the cortical surface. 
*   Adjacent columns process different sensory modalities for the same body part. 
*   For example, a column in area 3b responds mainly to cutaneous stimulation from rapidly adapting [[mechanoreceptors]], while the adjacent column in area 3a responds to deep stimulation from slowly adapting mechanoreceptors.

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
