---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1138
---

# Receptor Adaptation

### Overview of Receptor Adaptation

Receptor adaptation is a fundamental property of the sensory system where a receptor responds to a continuous, sustained sensory stimulus with a high impulse rate at first, but then progressively decreases the rate of [[Action Potential|action potentials]] until they are generated at a very slow rate or cease altogether. 

This physiologic phenomenon ensures that the [[central nervous system]] is not constantly bombarded with irrelevant background information (like the feeling of clothes on the skin), allowing it to remain sensitive to new or changing stimuli.

> [!warning] Diagram Alert
> graph showing the frequency of action potentials over time for both rapidly adapting and slowly adapting receptors when a constant stimulus is applied

### Mechanisms of Receptor Adaptation

The exact mechanisms of adaptation vary among different sensory receptors, but they have been most extensively studied in the Pacinian corpuscle, a deep cutaneous mechanoreceptor. Adaptation generally occurs through two primary mechanisms:

1. **Mechanical Readjustment (Viscoelastic Property):** 
   When a compressive force is continuously applied to a Pacinian corpuscle, the initial deformation distorts the central nerve fiber, eliciting a [[receptor potential]]. However, the fluid within the concentric layers of the corpuscle rapidly redistributes to equalize the pressure. Once the pressure is equalized, the receptor potential drops to zero, even though the external compression is still present. 
2. **Electrical Accommodation:**
   Even if the central nerve fiber remains deformed, the nerve membrane itself gradually becomes less responsive to the stimulus. This is known as [[accommodation]] and is primarily caused by the progressive inactivation of voltage-gated sodium channels in the nerve fibril membrane, which prevents the continuous generation of action potentials.

*Note: While peripheral receptors adapt to stimuli, extreme adaptation can also occur centrally. For example, the rapid adaptation to taste sensations is only partially due to the [[taste buds]] themselves; the final, extreme degree of adaptation occurs within the central nervous system*.

### Classification of Receptors Based on Adaptation Rate

Sensory receptors are broadly classified into two categories based on how quickly they adapt to a continuous stimulus:

#### 1. Rapidly Adapting Receptors (Phasic Receptors)
Phasic receptors adapt almost completely and very quickly (within milliseconds to seconds) to a sustained stimulus. 
*   **Function:** They are specialized to detect changes in stimulus strength, such as the velocity or acceleration of a stimulus. They filter out steady stimuli and prevent the brain from being distracted by constant, non-threatening environmental factors.
*   **Examples:**
    *   **[[Pacinian corpuscles]]:** Detect rapid vibration and deep pressure. They adapt to extinction in a few hundredths of a second.
    *   **Meissner's corpuscles:** Detect light touch, slow vibrations, and texture changes. 
    *   **Hair follicle receptors:** Detect movement of hair on the skin.

#### 2. Slowly Adapting Receptors (Tonic Receptors)
Tonic receptors adapt very little and continue to transmit impulses to the brain as long as the stimulus is present (for minutes to hours). 
*   **Function:** They keep the brain constantly apprised of the status of the body and its relationship to its surroundings. 
*   **Examples:**
    *   **Muscle spindles and Golgi tendon organs:** Continuously monitor muscle length, tension, and joint posture.
    *   **[[Nociceptors]] (Pain receptors):** Continue to fire as long as tissue damage is occurring. Rapid adaptation to pain would be highly detrimental, as the warning signal of tissue damage would be lost.
    *   **Baroreceptors and [[Chemoreceptors]]:** Monitor blood pressure and blood chemistry constantly.
    *   **[[Merkel cells]] and [[Ruffini endings]]:** Detect sustained pressure and skin stretch.

### Summary Comparison Table

| Feature | Phasic Receptors (Rapidly Adapting) | Tonic Receptors (Slowly Adapting) |
| :--- | :--- | :--- |
| **Response to constant stimulus** | Quick decline in action potential firing rate | Sustained action potential firing |
| **Primary physiological role** | Detecting changes (velocity, acceleration) | Continuous monitoring (status, posture, danger) |
| **Sensory modality** | Vibration, dynamic touch | Pain, steady pressure, muscle tension, blood pressure |
| **Key Examples** | Pacinian corpuscles, Meissner's corpuscles | Nociceptors, Muscle spindles, Merkel cells |

> **Mnemonic for Cutaneous Mechanoreceptor Adaptation:**
> **"PAC-Man is FAST, MERmaids are SLOW"**
> *   **PAC**inian and **M**eissner corpuscles are **FAST** (Rapidly adapting / Phasic receptors).
> *   **MER**kel cells and **R**uffini endings are **SLOW** (Slowly adapting / Tonic receptors).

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
