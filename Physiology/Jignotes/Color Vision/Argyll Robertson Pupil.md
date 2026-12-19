---
status: pending
tags: []
subject: Physiology
topic: Color Vision
up: 1438
---

# Argyll Robertson Pupil

### Definition & Clinical Presentation
An Argyll Robertson pupil is a classic, highly specific neurological sign characterized by pupils that are small (miotic) and fail to constrict in response to light, but maintain a normal and brisk constriction during accommodation (focusing on a near object). 

### Etiology
This condition is a hallmark diagnostic sign of late-stage central nervous system disease, most notably [[Syphilis|tertiary syphilis]] (also referred to as [[neurosyphilis]]). It is frequently observed in patients suffering from [[tabes dorsalis]] or syphilitic meningitis. The underlying damage is caused by the presence of infectious spirochetes within the subarachnoid space. 

### Pathophysiology
The exact mechanism is related to a highly localized lesion in the midbrain that spares vision and accommodation but destroys the light response pathway.
1. **Interruption of the Light Reflex:** Normally, optic tract fibers project to the pretectal area (specifically the olivary pretectal nucleus) in the midbrain. The pretectal area then signals the bilateral Edinger-Westphal nucleus, which provides parasympathetic innervation to the pupillary sphincter muscle to constrict the pupil. In patients with an Argyll Robertson pupil, the fibers connecting the optic tract to the pretectal area are damaged, abolishing the [[pupillary light reflex]].
2. **Chronic Miosis (Small Pupil):** The nerve fibers traveling from the pretectal area to the Edinger-Westphal nucleus are largely of the inhibitory type. When this inhibitory input is destroyed by the syphilitic lesion, the Edinger-Westphal nucleus becomes chronically overactive. This constant baseline activity causes the pupils to remain mostly constricted (small) at all times.
3. **Preserved Accommodation Reflex:** When the eyes fixate on a near object, a different set of signals causes lens accommodation, eye convergence, and a mild degree of pupillary constriction. Because the neural pathways that mediate the [[accommodation reflex]] bypass the damaged pretectal area, the Edinger-Westphal nucleus can still be successfully stimulated during near-object fixation. 
4. **Preserved Vision:** Despite the loss of the light reflex, the patient's vision is completely maintained because the optic tract fibers that project to the lateral geniculate nucleus for visual processing are not destroyed.

> [!warning] Diagram Alert
> neural pathway showing a localized lesion in the pretectal area of the midbrain disrupting the light reflex circuit while sparing the lateral geniculate nucleus and the accommodation reflex pathways

### Clinical Summary Table

| Reflex / Function | Status in Argyll Robertson Pupil | Underlying Reason |
| :--- | :--- | :--- |
| **Pupillary Light Reflex** | **Absent** | Damage to optic tract fibers projecting to the pretectal area. |
| **Accommodation Reflex** | **Intact** | Pathways for near-gaze bypass the damaged pretectal area and successfully stimulate the Edinger-Westphal nucleus. |
| **Resting Pupil Size** | **Small (Miotic)** | Loss of inhibitory fibers from the pretectal area causes chronic activation of the Edinger-Westphal nucleus. |
| **Vision** | **Intact** | Optic tract fibers projecting to the lateral geniculate nucleus are preserved. |

### Mnemonics to Remember
*   **ARP PRA:** **A**rgyll **R**obertson **P**upil = **A**ccommodation **R**eflex **P**resent, **P**upillary **R**eflex **A**bsent.
*   **The "Prostitute's Pupil":** It *accommodates* but it does not *react* (a historical and memorable medical pun directly linking the sign to its most common sexually transmitted etiology, syphilis).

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
