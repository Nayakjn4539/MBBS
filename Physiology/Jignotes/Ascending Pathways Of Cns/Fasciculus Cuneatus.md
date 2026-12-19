---
status: pending
tags: []
subject: Physiology
topic: Ascending Pathways Of Cns
up: 1165
---
# Fasciculus Cuneatus

### Overview of Fasciculus Cuneatus
The Fasciculus Cuneatus (also historically known as the Tract of Burdach) is a major ascending sensory tract within the Dorsal Column-Medial Lemniscal Pathway (DCML) of the [[Central Nervous System]]. Located in the lateral portion of the Dorsal Column of the Spinal Cord, it is exclusively responsible for transmitting specific sensory information from the upper limbs and the upper trunk (from spinal segment T6 and above).

### Sensory Modalities Carried
The Fasciculus Cuneatus carries highly myelinated, rapidly conducting sensory signals from mechanoreceptors and proprioceptors. The primary modalities include:
*   **Conscious Proprioception:** Awareness of body position and movement in space.
*   **Discriminatory Touch (Fine Touch):** Detailed tactile information, including two-point discrimination.
*   **Vibration Sense:** Perception of oscillatory mechanical stimuli (via [[Pacinian corpuscles]]).
*   **Stereognosis:** The ability to perceive and recognize the form of an object using touch.

### Anatomical Pathway
The transmission of sensory data through the Fasciculus Cuneatus follows a classic three-neuron chain:

**1. [[Gustatory Afferent Pathways#First-Order Neurons|First-Order Neurons]]**
*   **Location:** Cell bodies are located in the [[Dorsal Root Ganglion]] (DRG).
*   **Course:** Sensory fibers from the upper body enter the Spinal Cord via the Dorsal Root. Instead of synapsing immediately, these fibers ascend **ipsilaterally** (on the same side) within the lateral portion of the Dorsal Column as the Fasciculus Cuneatus.

**2. [[Gustatory Afferent Pathways#Second-Order Neurons|Second-Order Neurons]]**
*   **Location:** Synapse occurs at the Nucleus Cuneatus in the lower Medulla Oblongata.
*   **Course:** After synapsing, the axons of the second-order neurons cross over to the contralateral side of the brainstem (decussation). This crossing forms the Internal Arcuate Fibers. Once crossed, the fibers ascend through the brainstem as a compact bundle called the Medial Lemniscus.

**3. [[Gustatory Afferent Pathways#Third-Order Neurons|Third-Order Neurons]]**
*   **Location:** The Medial Lemniscus fibers synapse in the [[Ventral Posterolateral Nucleus]] (VPL) of the [[Thalamus]].
*   **Course:** From the Thalamus, third-order fibers travel through the Internal Capsule and terminate in the [[Primary Somatosensory Cortex]] located in the Postcentral Gyrus of the Parietal Lobe.

> [!warning] Diagram Alert
> Flowchart showing the three-neuron chain of the Dorsal Column-Medial Lemniscal pathway, starting from peripheral receptors in the upper limb, synapsing at the nucleus cuneatus in the medulla, crossing over, and ascending to the thalamus and somatosensory cortex.

### Topographical Organization
In the Spinal Cord, the Dorsal Column is topographically organized. 
*   Fibers added from the lower body are pushed medially.
*   Fibers added from the upper body are added laterally.
Therefore, the Fasciculus Cuneatus (upper body, T6 and above) sits **laterally**, while the [[Fasciculus Gracilis]] (lower body, below T6) sits **medially**.

### Comparison: Fasciculus Cuneatus vs. Fasciculus Gracilis

| Feature | Fasciculus Cuneatus (Tract of Burdach) | Fasciculus Gracilis (Tract of Goll) |
| :--- | :--- | :--- |
| **Spinal Level** | T6 and above | Below T6 |
| **Body Region** | Upper limbs, upper trunk, neck | Lower limbs, lower trunk |
| **Position in Dorsal Column** | Lateral | Medial |
| **Synapse in Medulla** | Nucleus Cuneatus | Nucleus Gracilis |
| **Sensory Modalities** | Proprioception, Touch, Vibration | Proprioception, Touch, Vibration |

> **Mnemonic for Dorsal Columns:**
> *   **G**racilis is for the **G**round (Lower body/legs).
> *   **C**uneatus is for the **C**hest/**C**laws (Upper body/arms).

### Clinical Significance and Lesions

**1. Ipsilateral Deficits (Spinal Cord Lesions)**
Because the Fasciculus Cuneatus ascends ipsilaterally and does not cross over until the Medulla, a unilateral lesion in the Spinal Cord (e.g., cervical spine injury) will result in **ipsilateral loss** of fine touch, vibration, and conscious proprioception in the upper limb of the affected side.

**2. [[Brown-Séquard Syndrome]]**
A lateral hemisection of the Spinal Cord affects the Fasciculus Cuneatus on the injured side. 
*   **Result:** Ipsilateral loss of dorsal column sensations (touch, vibration, proprioception) below the level of the lesion, combined with contralateral loss of pain and temperature (due to concurrent damage to the [[Anterolateral System]] / Spinothalamic Tract).

**3. Sensory Ataxia**
Damage specifically to the Dorsal Column Pathway compromises Proprioception. Without knowing where the limbs are in space, patients develop an unsteady, stomping gait.
*   **Romberg Sign:** Patients will be able to maintain balance with their eyes open (using visual compensation) but will sway or fall when their eyes are closed, indicating a positive Romberg Test due to dorsal column damage. 

**4. [[Dissociated Anesthesia]]**
Refers to a clinical scenario where certain sensory modalities are lost while others are preserved. Because the Fasciculus Cuneatus travels separately from the Spinothalamic Tract, selective lesions (like [[Syringomyelia]] or [[Tabes Dorsalis]]) can impair specific sensations (like proprioception and vibration) while leaving pain and temperature intact, or vice versa.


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
