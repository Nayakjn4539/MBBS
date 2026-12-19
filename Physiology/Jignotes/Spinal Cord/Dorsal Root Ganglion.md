---
status: pending
tags: []
subject: Physiology
topic: Spinal Cord
up: 1154
---

# Dorsal Root Ganglion

### Anatomical Location and Structure
The dorsal root ganglion (DRG) is a nodule located on the dorsal root of each spinal nerve, situated just outside the spinal cord within the intervertebral foramen. It serves as the primary relay center for transmitting sensory information from the periphery to the [[central nervous system]] (CNS). 

*   **Composition:** It is composed entirely of the cell bodies of primary afferent neurons (first-order sensory neurons) and surrounding supporting glial cells.
*   **Absence of Synapses:** Unlike autonomic ganglia, the dorsal root ganglion does not contain synapses; it simply houses the cell bodies of the sensory fibers passing through it.

> [!warning] Diagram Alert
> diagram showing a cross-section of the spinal cord, dorsal and ventral roots, spinal nerve, and the location of the dorsal root ganglion with a pseudounipolar neuron

### Cellular Characteristics
The predominant cell type within the dorsal root ganglion is the **pseudounipolar neuron**. 

*   **Structure:** These neurons lack typical dendrites. Instead, a single short process arises from the soma (cell body) and quickly bifurcates into two branches (a "T" shape):
    1.  **Peripheral process**: Travels outward through the peripheral nerve to supply [[sensory receptors]] in the skin, muscles, joints, or viscera.
    2.  **Central process**: Travels inward via the dorsal root to enter the gray matter of the spinal cord or ascend directly to the brainstem.
*   **Conduction:** An [[action potential]] generated at the peripheral sensory receptor travels continuously along the peripheral process and seamlessly continues into the central process, bypassing the cell body entirely. 

### Role in Sensory Pathways
The dorsal root ganglion houses the cell bodies for multiple modalities of somatic sensation and visceral sensation. The nerve fibers entering the DRG are classified by diameter, myelination, and conduction velocity:

| Fiber Type | Myelination | Conduction Speed | Primary Sensory Modalities Handled |
| :--- | :--- | :--- | :--- |
| **Type Aα fibers / Ia, Ib** | Heavy | Very Fast | Proprioception (from muscle spindles, Golgi tendon organs) |
| **Type Aβ fibers / II** | Heavy | Fast | Fine touch, vibration, sustained pressure ([[mechanoreceptors]]) |
| **Type Aδ fibers / III** | Light | Moderate | Fast pain (sharp/pricking), cold temperature |
| **Type C fibers / IV** | None | Slow | Slow/chronic pain (burning/aching), warm temperature, itch |

*   **Dorsal column-medial lemniscus pathway**: The central processes of large, myelinated DRG cells (carrying fine touch and proprioception) ascend directly ipsilaterally in the dorsal columns (fasciculus gracilis and cuneatus) without synapsing until they reach the medulla.
*   **[[Anterolateral system]]**: The central processes of small, lightly myelinated or unmyelinated DRG cells (carrying pain and temperature) synapse immediately or shortly after entering the dorsal horn of the spinal cord.

### Clinical Significance

#### 1. [[Shingles]] ([[HSV Infection|Herpes Zoster]])
*   **Pathophysiology:** During an initial chickenpox infection, the [[varicella-zoster virus]] infects the sensory nerve endings and travels via retrograde axonal transport to the dorsal root ganglion, where it remains dormant for years or decades.
*   **Clinical Presentation:** When reactivated (often due to stress or declining immunity), the virus travels orthogradely down the peripheral axon, causing a painful, vesicular rash. 
*   **Distribution:** Because the virus is restricted to a specific dorsal root ganglion, the rash strictly follows a singular dermatome (belt-like distribution) and does not cross the body's midline.

#### 2. Chronic and Neuropathic Pain
*   **Reflex Sympathetic Dystrophy**: After nerve injury, sympathetic nerve fibers can aberrantly sprout and overgrow into the dorsal root ganglia of the injured sensory nerves. Sympathetic discharge then triggers severe, spontaneous neuropathic pain (causalgia), [[hyperalgesia]], and allodynia.
*   **Pharmacological Target:** The DRG is a key target for modern analgesics. 
    *   **Opioids**: Target presynaptic and postsynaptic opioid receptors in the DRG and spinal cord to decrease calcium influx, reducing the release of pain transmitters like Substance P and glutamate.
    *   **Nav1.8 channels**: A specific type of tetrodotoxin-resistant voltage-gated sodium channel exclusively expressed on nociceptive neurons in the DRG, making it an active target for chronic pain medications (like [[mexiletine]]).

#### 3. Sensory Neuropathies
*   Lesions directly affecting the dorsal root ganglion (such as toxic neuropathies from heavy metals or certain chemotherapies) selectively cause peripheral sensory loss and sensory ataxia with preserved motor function.

### Funny Mnemonic
To remember the characteristics of the DRG neuron, think: **"DRG cells are P.R.O.s"**
*   **P**seudounipolar structure
*   **R**elay station (no synapses inside)
*   **O**utside the CNS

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
