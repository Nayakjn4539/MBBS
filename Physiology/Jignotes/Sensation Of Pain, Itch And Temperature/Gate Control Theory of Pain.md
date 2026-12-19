---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1180
---

# Gate Control Theory of Pain

The **Gate Control Theory of Pain**, originally proposed by Melzack and Wall, postulates that non-painful tactile sensations can override and suppress painful sensations. According to this theory, pain transmission can be modulated by peripheral mechanisms that act as a "gate" within the dorsal horn of the spinal cord. 

## Mechanism of Action
The core principle relies on the interaction between different types of afferent nerve fibers competing for transmission at the level of the spinal cord:
*   **Pain Transmission:** Noxious (painful) stimuli are transmitted via small, slow-conducting Aδ fibers and Sensation Of Pain, Itch And Temperature. These fibers synapse onto a projection neuron in the spinal cord (specifically within the [[substantia gelatinosa]]), sending the pain signal up to the [[sensory cortex]] via the spinothalamic tract.
*   **Tactile Transmission:** Non-painful mechanical stimuli (like touch, rubbing, or vibration) are transmitted via large, fast-conducting, heavily myelinated Aβ fibers.
*   **Closing the Gate:** As the Aβ fibers enter the dorsal horn, they give off collateral branches that stimulate a local inhibitory interneuron.
*   **Presynaptic Inhibition:** Activation of this inhibitory interneuron leads to the [[Presynaptic Inhibition and Facilitation#Presynaptic Inhibition|presynaptic inhibition]] of the incoming Aδ fibers and C fibers. This effectively "closes the gate," preventing the pain signals from reaching the projection neuron and traveling to the [[central nervous system]].

> [!warning] Diagram Alert
> Flowchart demonstrating the Gate Control Theory showing A-beta fibers stimulating an inhibitory interneuron which blocks the signal from C-fibers and A-delta fibers to the projection neuron in the spinal cord

## Summary of Nerve Fibers Involved

| Fiber Type | Sensation Carried | Conduction Speed | Role in Gate Control |
| :--- | :--- | :--- | :--- |
| **Aβ fibers** | Non-painful tactile (Touch, Massage, Vibration) | Fast (highly myelinated) | **Closes the gate** by activating the inhibitory interneuron. |
| **Aδ fibers** | Fast pain (Sharp, localized) | Intermediate (lightly myelinated) | **Opens the gate** to transmit pain signals. |
| **C fibers** | Slow pain (Dull, aching, diffuse) | Slow (unmyelinated) | **Opens the gate** to transmit pain signals. |

## Clinical Applications and Applied Physiology
The principles of the Gate Control Theory form the physiological basis for several common pain relief practices:
*   **Tactile Stimulation:** The natural instinct to rub, massage, or press a bumped knee or stubbed toe provides relief because the tactile stimulation activates Aβ fibers, thereby inhibiting pain transmission.
*   **Transcutaneous Electrical Nerve Stimulation (TENS):** TENS units deliver a low-voltage electrical current to the skin, deliberately activating the large-diameter Aβ fibers to block pain signals from reaching the brain.
*   **Acupuncture:** The analgesic effects of acupuncture are mediated, in part, by the gate control mechanism, along with the stimulated release of endorphins.
*   **Relief of Pruritus (Itching):** Simple scratching temporarily relieves itching because it activates large, fast-conducting afferents that gate transmission in the dorsal horn, functioning in a manner directly analogous to the inhibition of pain.

> **Mnemonic:**
> **A-B**eta **B**locks **C**-fiber pain! (Think of the **B**eta fibers acting as the **B**ouncer at the gate).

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
