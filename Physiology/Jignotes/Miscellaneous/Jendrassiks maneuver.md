---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1546
---

### Jendrassik's Maneuver

**Definition and Procedure**
Jendrassik's maneuver is a specific clinical technique used to facilitate or enhance the elicitation of deep tendon reflexes, most notably the knee jerk reflex (patellar reflex). It is employed during a neurologic exam when a patient's reflexes appear unusually weak, sluggish, or seemingly absent.
*   **The Technique:** The patient is instructed to hook the flexed fingers of their hands together in front of their chest and attempt to forcefully pull their hands apart using an isometric contraction. While the patient is actively engaged in pulling, the clinician simultaneously taps the target tendon with a reflex hammer to elicit the reflex. 

> [!warning] Diagram Alert
> illustration of a patient performing Jendrassik's maneuver by hooking fingers together and pulling, while a clinician taps their patellar tendon with a reflex hammer

**Neurophysiological Mechanism of Action**
The physiological basis of Jendrassik's maneuver relies on the modulation of the [[stretch reflex]] arc. The facilitation of the reflex occurs through the following sequence of events:
1.  **Sensory Generation:** The strong, voluntary isometric contraction of the upper extremities generates massive proprioceptive input and afferent impulses from the muscles, tendons, and joints of the hands and arms.
2.  **Central Activation:** This intense sensory input travels up the spinal cord to activate specific supraspinal centers within the brain.
3.  **Descending Influence:** The activated supraspinal centers stimulate motor [[descending pathways]] (such as the reticulospinal and vestibulospinal tracts) that project back down the spinal cord.
4.  **Gamma Motor Neuron Discharge:** These descending signals specifically increase the efferent discharge of [[gamma motor neurons]] (γ-motor neurons) located in the ventral horn of the spinal cord. 
5.  **Muscle Spindle Sensitization:** Increased gamma motor neuron activity causes the contractile polar ends of the [[intrafusal muscle fibers]] to shorten. This actively stretches the non-contractile central receptor region of the [[muscle spindle]], thereby increasing its baseline sensitivity to stretch.
6.  **Reflex Amplification:** Because the muscle spindle is now "pre-sensitized" by the gamma system, a standard tap on the patellar tendon results in a much larger volley of impulses traveling via Ia afferent fibers back to the [[alpha motor neurons]]. This produces a more robust and visible reflex contraction of the muscle.

**Clinical Significance**
*   **Preventing False Negatives:** It helps clinicians differentiate between true areflexia (a complete absence of a reflex, which strongly indicates a lower motor neuron lesion or severe [[Inherited Peripheral Neuropathy|peripheral neuropathy]]) and a reflex that is simply difficult to elicit in a normal patient.
*   **Patient Distraction:** In addition to its direct neurophysiological effects, the maneuver requires intense concentration from the patient. This acts as a powerful cognitive distraction, preventing the patient from consciously or subconsciously tensing their lower limb muscles, which could otherwise suppress the [[reflex arc]].

**Mnemonic to Remember the Mechanism:**
**J**ust **E**nhance **N**erve **D**ischarge: **R**ecruit **A**rms to **S**timulate **S**upraspinal **I**nput, **K**icking up γ-motor tone!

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
