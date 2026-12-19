---
status: pending
tags: []
subject: Physiology
topic: Posture And Locomotion
up: 1252
---

# Supporting Reactions

#### Overview of Supporting Reactions
*   **Definition:** Supporting reactions are complex spinal reflexes that play a fundamental role in maintaining posture and facilitating locomotion. 
*   **Physiological Context:** These reflexes are heavily studied in spinal preparations (e.g., spinal animals where the brain's influence on the spinal cord is removed). Following the recovery phase of [[spinal shock]], the threshold for spinal reflexes steadily drops, causing stretch reflexes to become hyperactive. This hyperactivity manifests prominently as supporting reactions.
*   **Classification:** There are two main types of supporting reactions, though the most prominently demonstrated and physiologically vital for upright posture is the Positive supporting reaction.

#### Positive Supporting Reaction (PSR)
The Positive supporting reaction is an essential postural reflex that transforms a flexible limb into a stiff structure capable of bearing weight.

*   **Alternative Name:** Magnet reaction.
*   **Eliciting Stimulus:** When a solid object or finger is placed on the sole of the foot of a spinal animal and then gradually withdrawn, the limb of the animal extends, effectively "following" the examining finger as if drawn to it by magnetic force.
*   **Receptor Activation:** The reflex is initiated by the stimulation of tactile receptors located on the sole of the foot.
*   **Afferent Pathways:** The sensory signals travel via both tactile afferent fibers and proprioceptive afferents to the spinal cord.
*   **Motor Response:** The resulting efferent motor output simultaneously contracts the extensor muscles (and co-activates antagonists), transforming the limb into a rigid pillar.
*   **Systemic Coordination:** This reflex does not happen in isolation. The activation of the PSR in one limb typically causes the other limbs to also become rigid, providing a coordinated base to support the animal against gravity.

> [!warning] Diagram Alert
> flowchart showing tactile stimulus on the sole of the foot leading to activation of tactile and proprioceptive afferents and resulting in extensor muscle contraction to form a rigid pillar

#### Summary of PSR Components

| Feature | Physiological Description |
| :--- | :--- |
| **Trigger** | Pressure/tactile stimulus applied to the sole of the foot |
| **Sensory Receptors** | Tactile receptors |
| **Afferent Transmission** | Tactile and proprioceptive afferents |
| **Motor Execution** | Coordinated limb extension |
| **Functional Outcome** | Transforms the limb into a rigid pillar to resist gravity |

#### Mnemonic for Positive Supporting Reaction

To easily remember the characteristics and function of the PSR, remember the word **MAGNET**:
*   **M**echanical touch on the sole triggers it
*   **A**ffererent pathways (tactile & proprioceptive) carry the signal
*   **G**ravity is actively resisted
*   **N**et effect is whole-body support (other limbs become rigid)
*   **E**xtension of the limb follows the stimulus
*   **T**ransforms the limb into a rigid pillar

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
