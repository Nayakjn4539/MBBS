---
status: pending
tags: []
subject: Physiology
topic: Spinal Cord
up: 1157
---

# Substantia Gelatinosa

### Anatomical Location and Structure

The substantia gelatinosa is a highly specialized region of gray matter located in the dorsal horn of the spinal cord. 
*   **Rexed Laminae:** It specifically comprises lamina II and lamina III of the spinal cord gray matter.
*   **Topography:** It sits just deep to the lamina marginalis (lamina I) and the tract of Lissauer. 

> [!warning] Diagram Alert
> Cross section of the spinal cord highlighting the dorsal horn, emphasizing Laminae II and III (Substantia Gelatinosa), the tract of Lissauer, and the ascending anterolateral pathway

### Afferent Input and Pain Transmission

The primary function of the substantia gelatinosa is the reception, modulation, and relay of nociceptive (pain) and thermal signals from the periphery. 
*   **Target of Slow-Chronic Pain:** The region serves as the major termination site for the [[paleospinothalamic pathway]], which transmits slow-burning, chronic pain.
*   **Nerve Fibers:** It receives peripheral sensory input almost entirely from unmyelinated type C pain fibers (which carry slow-chronic pain), alongside some signals from small, myelinated type Aδ fibers.

### The Paleospinothalamic Pathway

The relay of pain signals through the substantia gelatinosa follows a highly specific sequence within the spinal cord:
1.  **First-Order Neurons:** Peripheral type C pain fibers enter the spinal cord and terminate directly on neurons within the substantia gelatinosa (laminae II and III).
2.  **Short Interneurons:** After synapsing, the signals are relayed through one or more short-fiber interneurons located within the dorsal horn.
3.  **Second-Order Neurons:** The signals ultimately enter lamina V of the dorsal horn, where the final neurons in this spinal series are located.
4.  **Decussation and Ascent:** The long axons of these lamina V neurons cross over to the opposite side of the spinal cord through the [[anterior commissure]] and ascend to the brain via the anterolateral pathway.

### Role in the Gate Control Theory of Pain

The substantia gelatinosa plays a central regulatory role in the **[[Gate control theory of pain]]** (postulated by Melzack and Wall), serving as the "gate" that determines whether pain signals reach the brain.
*   **The Mechanism:** Non-painful mechanical sensations (like rubbing or massaging the skin) are carried by large, myelinated type Aβ fibers. 
*   **Overriding Pain:** Activation of these type Aβ fibers stimulates an inhibitory interneuron in the spinal cord.
*   **The Result:** This inhibitory action "closes the gate," preventing the projection neuron in the substantia gelatinosa from transmitting the painful stimuli (carried by type Aδ fibers and type C fibers) up to the [[thalamus]] and [[sensory cortex]]. This physiological principle forms the basis for pain relief via transcutaneous electrical nerve stimulation (TENS) or simple physical massage of an injured area.

### Summary Table: Substantia Gelatinosa Overview

| Feature | Description |
| :--- | :--- |
| **Location** | Dorsal horn of the spinal cord |
| **Rexed Laminae** | Lamina II and Lamina III |
| **Primary Input** | Type C pain fibers (slow-chronic pain) and type Aδ fibers |
| **Major Pathway** | Paleospinothalamic pathway |
| **Key Clinical Function** | Site of pain modulation in the Gate control theory of pain |

> **Mnemonic:** 
> To remember the Rexed laminae associated with this structure, think: **"Substantia Gela-TWO-nosa and THREE-nosa."** It perfectly matches Lamina II and Lamina III!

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
