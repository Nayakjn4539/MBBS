---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1423
---

# Optic Tract

### Anatomy and Origin
The optic tract is a critical white matter structure within the [[visual pathway]] that serves as a direct continuation of the [[optic nerve]] fibers after they pass through the [[optic chiasm]]. 

The organization of nerve fibers within the optic tract is highly specific:
*   It contains fibers from the **temporal half** of the ipsilateral [[retina]], which remain uncrossed.
*   It also contains fibers from the **nasal half** of the contralateral retina, which decussate (cross over) at the optic chiasm.
*   Consequently, each optic tract carries visual information pertaining entirely to the **contralateral visual field**. 

### Course and Subcortical Destinations
Instead of traveling to a single destination, the fibers within the optic tract diverge to synapse in several distinct subcortical regions. This divergence allows the visual system to mediate both conscious vision and unconscious visual reflexes:

1.  **Lateral Geniculate Nucleus (LGN):** The vast majority of optic tract fibers synapse in the dorsal lateral geniculate nucleus of the [[thalamus]]. From the LGN, visual signals are carried via the optic radiation (also called the [[geniculocalcarine tract]]) directly to the [[primary visual cortex]] located around the calcarine fissure of the occipital lobe.
2.  **Pretectal Area:** Some fibers bypass the LGN and project to the pretectal area located in the midbrain. This connection is essential for mediating the [[pupillary light reflex]] and the [[accommodation reflex]].
3.  **Superior Colliculus:** Other collateral fibers terminate in the superior colliculus, a brainstem structure that coordinates rapid eye movements ([[saccades]]) in response to visual stimuli.
4.  **[[Suprachiasmatic Nucleus]]:** A small number of fibers project to the suprachiasmatic nucleus of the Adrenal Gland. This pathway is vital for regulating the body's [[circadian rhythm]] in response to environmental light and dark cycles.

> [!warning] Diagram Alert
> schematic drawing showing the visual pathway from the retinas through the optic nerves optic chiasm optic tracts lateral geniculate bodies and visual radiations to the occipital cortex

### Clinical Significance and Lesions
Because the optic tract carries information from the contralateral visual field of *both* eyes, lesions here produce highly characteristic visual field deficits.

*   **Homonymous Hemianopsia:** Interruption or damage to the entire optic tract on one side results in the complete loss of vision in the contralateral visual field. 
    *   *Clinical Example:* A lesion of the **right optic tract** produces a **left homonymous hemianopsia** (blindness in the left half of the visual field for both eyes).
*   Unlike lesions of the optic nerve, which cause blindness in a single eye (ipsilateral blindness), or lesions of the optic chiasm, which typically cause [[Optic Chiasm#Bitemporal Hemianopsia|bitemporal hemianopsia]], optic tract lesions strictly and globally affect the opposite visual field.

### Summary of Visual Pathway Lesions

| Site of Lesion | Visual Field Defect | Underlying Mechanism |
| :--- | :--- | :--- |
| **Optic Nerve** | Ipsilateral blindness | Complete transection of all sensory fibers from one retina. |
| **Optic Chiasm** | Bitemporal hemianopsia | Damage to the crossing fibers originating from the nasal halves of both retinas. |
| **Optic Tract** | Contralateral homonymous hemianopsia | Disruption of fibers from the ipsilateral temporal retina and the contralateral nasal retina. |

### Mnemonic
**"Tract Tracks the Opposite"**
The Optic **Tract** carries the visual field of the **Opposite** side (Right tract = Left visual field, Left tract = Right visual field), because the **N**asal fibers cross but the **T**emporal fibers stay on track (ipsilateral).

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
