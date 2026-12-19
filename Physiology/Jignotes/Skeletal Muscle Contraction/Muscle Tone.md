---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 97
---

# Muscle Tone

**Definition**
Muscle tone (or tonus) is the continuous, passive, and partial contraction of a resting skeletal muscle, or its inherent resistance to passive stretch. Even when a muscle is completely relaxed at rest, a certain amount of tautness and firmness remains. 

**Mechanism of Muscle Tone**
*   **Neural Origin:** Normal skeletal muscle fibers do not contract without an [[action potential]] stimulating them. Thus, resting muscle tone is not an intrinsic property of the muscle fiber itself; it results entirely from a low-frequency, continuous rate of nerve impulses originating from the spinal cord.
*   **The Stretch Reflex Arc:** The baseline firing responsible for tone is driven primarily by the local [[stretch reflex]]. Muscle spindles (sensory mechanoreceptors arranged in parallel within the muscle) continuously detect stretch and send afferent signals via group Ia afferent fibers to the spinal cord. This triggers efferent signals via [[alpha motor neurons]] to cause low-level contraction in scattered [[motor units]].
*   **Gamma Motor Neuron Influence:** [[Gamma motor neurons]] innervate the [[intrafusal muscle fibers]] of the [[muscle spindle]]. By adjusting the tension of these intrafusal fibers, they set the spindle's sensitivity to stretch, thereby directly modulating muscle tone. 
*   **Supraspinal Control:** The spinal motor neurons are continually influenced by descending signals from the brain. The reticulospinal tract and vestibulospinal tract transmit impulses from the brainstem (such as the bulboreticular facilitatory area), which are further regulated by higher centers including the cerebral cortex, [[basal ganglia]], and [[cerebellum]].

> [!warning] Diagram Alert
> flowchart showing the stretch reflex arc and the descending supraspinal pathways contributing to resting skeletal muscle tone

**Functions of Muscle Tone**
1.  **Maintenance of Posture:** Supports the body in an erect posture against gravity with the expenditure of relatively little energy.
2.  **Joint Stabilization:** Provides continuous, dynamic tension across joints to prevent subluxation, maintain alignment, and prevent injury.
3.  **Action Readiness:** Keeps the contractile elements of the muscle in a state of readiness for rapid and smooth voluntary contraction.
4.  **Heat Production:** The constant low-level contraction of motor units contributes to baseline [[thermogenesis]] to maintain body temperature.

**Clinical Application: Abnormalities of Muscle Tone**
Alterations in muscle tone are hallmark signs in clinical neurology and help localize neurological lesions. If the sensory afferent fibers or motor efferent fibers are sectioned, the [[reflex arc]] is interrupted, and tone is abolished.

*   **Hypotonia (Flaccidity):**
    *   Characterized by decreased or absent muscle tone. The muscle feels soft, doughy, and offers little to no resistance to passive stretch.
    *   Typically occurs in a lower motor neuron lesion (e.g., [[Inherited Peripheral Neuropathy|peripheral neuropathy]], transection of a motor nerve) where the reflex arc is severed. 
    *   Also observed in [[cerebellar lesions]] due to loss of facilitatory input to the gamma motor neurons.

*   **Hypertonia:**
    *   Characterized by increased muscle tone.
    *   **Spasticity:** A velocity-dependent increase in resistance to passive stretch (e.g., the "clasp-knife" phenomenon). It is a classic sign of an upper motor neuron lesion (e.g., [[Stroke and Rheumatic Heart Disease|stroke]], spinal cord injury) due to the loss of descending inhibitory signals, leading to a hyperactive stretch reflex.
    *   **Rigidity:** A velocity-independent, constant resistance to passive movement throughout the entire range of motion (e.g., "lead-pipe" or "cogwheel" rigidity). Commonly seen in basal ganglia disorders such as [[Parkinson's Disease|Parkinson disease]].

**Mnemonic to remember UMN vs LMN lesions:**
*   **UPPER** Motor Neuron Lesion ➔ Everything goes **UP** (Tone goes UP/Spasticity, Reflexes go UP/Hyperreflexia, Toes go UP/Babinski sign).
*   **LOWER** Motor Neuron Lesion ➔ Everything goes **LOWER** (Tone goes DOWN/Flaccidity, Reflexes go DOWN/Hyporeflexia, Muscle mass goes DOWN/[[Remodeling of Muscle#Muscle Atrophy|muscle atrophy]]).

### Differentiating Tone in Neurological Lesions

| Feature | Upper Motor Neuron Lesion | Lower Motor Neuron Lesion |
| :--- | :--- | :--- |
| **Muscle Tone** | Increased (Spasticity) | Decreased (Flaccidity) |
| **Deep Tendon Reflexes** | Hyperactive (Hyperreflexia) | Hypoactive or Absent (Areflexia) |
| **Muscle Mass** | Maintained (Mild disuse atrophy may appear late) | Severe muscle atrophy |
| **Fasciculations** | Absent | Present |
| **Babinski Sign** | Present (upward going great toe) | Absent (downward going great toe) |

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
