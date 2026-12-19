---
status: pending
tags: []
subject: Physiology
topic: Limbic System
up: 1336
---

# Papez Circuit

**Definition and Overview**
* The Papez circuit is a major circuitous neural pathway in the brain thought to be involved in the cortical control of emotion and the formation of emotional experiences. 
* It interconnects various structures of the limbic system (redefined later by PD MacLean as the "visceral brain", which consists of the limbic lobe and its major connections in the forebrain, including the Adrenal Gland, [[amygdala]], and septum).
* It was initially described by the American neurologist and neuroanatomist James Papez in 1937.

> [!warning] Diagram Alert
> Flowchart of the Papez Circuit showing the cyclical connections between the Hippocampus, Mammillary bodies, Anterior thalamic nuclei, and Cingulate gyrus

**Pathway of the Papez Circuit**
The structures of the limbic system are interconnected by this continuous, closed-loop tract. The flow of neural signals generally follows a specific structural sequence:

1. **[[Hippocampus]]**: Acts as an origin point for the circuit's major connections.
2. **Mammillary body**: Signals travel from the hippocampus to the mammillary body of the hypothalamus.
3. **Anterior thalamic nuclei**: From the mammillary body, signals are relayed to the anterior thalamic nuclei via the mammillothalamic tract.
4. **Cingulate gyrus**: Signals project from the anterior thalamic nuclei upward to the cingulate gyrus via thalamic radiations.
5. **Return to Hippocampus**: The circuit completes as connecting tracts from the cingulate gyrus project back down to the hippocampus, establishing a cyclical loop.

**Summary Table of Connections**

| Origin Structure | Connecting Tract | Destination Structure |
| :--- | :--- | :--- |
| Hippocampus | Circuitous tracts | Mammillary body (in Hypothalamus) |
| Mammillary body | Mammillothalamic tract | Anterior thalamic nuclei |
| Anterior thalamic nuclei | Thalamic radiations | Cingulate gyrus |
| Cingulate gyrus | Circuitous tracts | Hippocampus |

**Mnemonic for the Papez Circuit**
*To remember the main structures in sequential order:*
"**H**igh **M**onkeys **A**lways **C**limb"
* **H** = Hippocampus
* **M** = Mammillary body
* **A** = Anterior thalamic nuclei
* **C** = Cingulate gyrus

**Physiological Significance**
* **Emotion**: It acts as the anatomical basis for the experience and expression of emotions.
* **Visceral and Autonomic Integration**: As part of the "visceral brain," it helps link emotional states with autonomic and visceral responses through its robust connections with the hypothalamus and other forebrain structures.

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
