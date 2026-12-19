---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1179
---

# Opiate Receptors

### Types of Opiate Receptors
There are three main classes of opiate receptors (also known as [[opioid receptors]]), each with various subtypes:
*   **$\mu$ (Mu) receptors** 
*   **$\kappa$ (Kappa) receptors** 
*   **$\delta$ (Delta) receptors**

### Mechanism of Action
All three classes of opiate receptors are **G-protein-coupled receptors (GPCRs)** that act by inhibiting the enzyme adenylyl cyclase. Their specific ionic mechanisms include:
*   **$\mu$ receptors:** Activation increases $K^+$ conductance. This leads to the hyperpolarization of central neurons and [[primary afferent fibers]].
*   **$\kappa$ and $\delta$ receptors:** Activation closes voltage-gated $Ca^{2+}$ channels.

### Endogenous Opioid Peptides
The natural ligands that bind to opiate receptors within the brain and spinal cord are known as [[endogenous opioid peptides]]. These are breakdown products of three large precursor protein molecules:
1.  *Pro-opiomelanocortin*
2.  *Proenkephalin*
3.  *Prodynorphin*

The most physiologically important endogenous opioids include:
*   **$\beta$-endorphin**: Primarily present in the Adrenal Gland and the [[pituitary gland]].
*   **Met-enkephalin and Leu-enkephalin**: Widely distributed in the brain stem and spinal cord, specifically within the portions of the analgesia system.
*   **Dynorphin**: Found mainly in the same areas as the enkephalins, but in much lower quantities.

### Role in Pain Modulation (The Analgesia System)
Opiate receptors and their endogenous ligands form the core of the brain's intrinsic analgesia system, which is capable of suppressing incoming pain signals. 
*   **Periaqueductal gray (PAG) and Periventricular areas:** These regions of the midbrain and upper pons are highly sensitive to opioids. Injection of minute quantities of [[morphine]] or endogenous opioids into these areas induces an extreme degree of analgesia. The PAG is a critical component of a descending pathway that modulates pain transmission.
*   **Brainstem descending pathways:** Neurons from the PAG project to and activate the nucleus raphe magnus (releasing [[serotonin]]) and the rostral ventromedial medulla (releasing [[norepinephrine]]). These pathways project down to the spinal cord to inhibit incoming pain signals.

### Presynaptic and Postsynaptic Inhibition in the Dorsal Horn
Within the superficial regions of the dorsal horn of the spinal cord, interneurons containing enkephalin and dynorphin terminate in the exact regions where incoming nociceptive afferent fibers synapse. Opioid receptors are strategically located on both the presynaptic terminals of the pain fibers and the postsynaptic dendrites of the dorsal horn neurons, allowing for a dual mechanism of inhibition:

*   **Presynaptic Inhibition:** Activation of presynaptic opioid receptors on the terminals of incoming **type C pain fibers** and **type A$\delta$ pain fibers** decreases $Ca^{2+}$ influx into the terminal. This reduction in calcium severely limits the exocytosis and release of pain-transmitting neurotransmitters such as glutamate and substance P.
*   **Postsynaptic Inhibition:** Activation of postsynaptic opioid receptors increases $K^+$ conductance, which hyperpolarizes the membrane of the dorsal horn neuron. This makes the postsynaptic neuron less responsive to any excitatory neurotransmitters that are released.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanisms of presynaptic and postsynaptic inhibition by opioids in the dorsal horn, detailing the reduction of calcium influx and the increase in potassium conductance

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
