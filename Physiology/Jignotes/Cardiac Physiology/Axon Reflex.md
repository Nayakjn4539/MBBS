---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 219
---

# Axon Reflex

The axon reflex is a specialized neural mechanism in which an impulse initiated in a sensory nerve by an injury or stimulus is relayed backward (antidromically) down other branches of the same sensory nerve fiber. This conduction pathway elicits localized physiological effects, predominantly vasodilation and localized tissue edema, without requiring integration by the [[central nervous system]] or the spinal cord.

#### Mechanism of Action

1. **Stimulation:** A localized injury or noxious stimulus activates peripheral [[nociceptors]] or sensory nerve endings in the skin.
2. **Orthodromic Conduction:** The generated [[action potential]] travels normally (orthodromically) along the afferent axon toward the spinal cord to register the sensation of pain or touch. 
3. **Antidromic Conduction:** Simultaneously, the impulse travels backward (antidromically) down adjacent terminal branches of the same sensory nerve fiber that innervate nearby [[blood vessels]].
4. **Neurotransmitter Release:** The impulse reaching the vascular terminals triggers the local release of potent vasodilator peptides.
5. **Vascular Response:** These peptides act directly on the arterioles and venules, inducing profound arteriolar dilation and increased capillary permeability.

> [!warning] Diagram Alert
> neural pathway showing orthodromic conduction from sensory receptors to the spinal cord, and antidromic conduction down an axonal branch to an adjacent arteriole causing vasodilation

#### Key Neurotransmitters

The primary mediators released at the central and peripheral terminations of these sensory C fibers include:
*   **Substance P:** A potent neuropeptide that dilates arterioles and significantly increases capillary permeability, causing fluid extravasation (edema).
*   **Calcitonin gene-related peptide (CGRP):** Works synergistically with substance P to produce robust and prolonged arteriolar dilation.

#### Clinical Application: The Triple Response of Lewis

The axon reflex is the primary mechanism behind the "flare" component of the [[triple response]], which is the normal cutaneous reaction to firm stroking or injury. 

| Phase | Time of Onset | Mechanism | Clinical Presentation |
| :--- | :--- | :--- | :--- |
| **Red Reaction** | ~10 seconds | Direct mechanical pressure causes local capillary dilation. | A red line appearing directly along the path of the stroke. |
| **Wheal** | Minutes | Increased capillary permeability and fluid extravasation mediated heavily by substance P. | Localized swelling and edema forming a raised bump over the stroke line. |
| **Flare** | Minutes | **Axon reflex** releasing CGRP and substance P causes adjacent arteriolar dilation. | Diffuse, mottled reddening spreading outward from the site of injury. |

> **Mnemonic:** To remember the components of the Triple Response, think **R**eally **W**ide **F**lare (**R**ed reaction, **W**heal, **F**lare).

#### Experimental and Diagnostic Evidence

The unique nature of the axon reflex is supported by classical physiological experiments:
*   **Independence from Sympathetic System:** The flare response persists even after a total sympathectomy, proving it is not mediated by sympathetic efferent nerves.
*   **Dependence on Local Sensory Branches:** The flare is present immediately after a nerve block or transaction *above* the site of injury (as the local branching remains intact).
*   **Abolition by Nerve Degeneration:** The flare is completely absent in locally anesthetized skin or in denervated skin after the sensory nerves have physically degenerated.
*   **Physiological Significance:** The axon reflex provides the only substantial evidence in the human body for a physiological effect resulting directly from antidromic conduction.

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
