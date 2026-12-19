---
status: pending
tags: []
subject: Physiology
topic: Secretion Of Saliva
up: 622
---

# Regulation of Salivary Secretion

Unlike most gastrointestinal secretions which are primarily controlled by hormones, [[salivary secretion]] is **exclusively controlled by neural mechanisms**. Both the parasympathetic nervous system and the [[Autonomic Nervous System|sympathetic nervous system]] influence the salivary glands, but their physiological effects differ significantly in both volume and composition.

#### 1. Autonomic Neural Control
Both divisions of the autonomic nervous system stimulate saliva production, but the parasympathetic system serves as the dominant, primary physiologic driver for the copious secretion required during a meal.

##### A. Parasympathetic Regulation (Copious, Watery Secretion)
*   **Origin:** Superior salivatory nucleus and inferior salivatory nucleus located at the juncture of the medulla and pons.
*   **Efferent Pathways:**
    *   *[[Facial Nerve]] (CN VII):* Carries preganglionic fibers to the submandibular ganglion, which then innervates the submandibular gland and sublingual gland.
    *   *[[Glossopharyngeal Nerve]] (CN IX):* Carries preganglionic fibers to the otic ganglion, which then innervates the parotid gland.
*   **Mechanism & Second Messengers:** [[Acetylcholine]] (ACh) and Substance P bind to muscarinic and tachykinin receptors on acinar cells, leading to a marked increase in cytosolic **Ca²⁺**.
*   **Physiological Effects:**
    *   Produces a large volume of watery, hypotonic saliva rich in electrolytes.
    *   Induces significant **vasodilation** (increasing local blood flow up to 10-fold) mediated by the release of vasoactive intestinal polypeptide (VIP) and [[bradykinin]].

##### B. Sympathetic Regulation (Thick, Viscous Secretion)
*   **Origin:** Upper thoracic spinal segments (T1-T3).
*   **Efferent Pathways:** Fibers synapse in the superior cervical ganglion and postganglionic fibers travel along the walls of blood vessels to reach the [[salivary glands]].
*   **Mechanism & Second Messengers:** [[Norepinephrine]] (NE) binds to β-adrenergic receptors on the acinar cells, elevating intracellular **cAMP**.
*   **Physiological Effects:**
    *   Causes a transient initial burst of secretion due to the contraction of surrounding myoepithelial cells.
    *   Ultimately *decreases* the overall volume of saliva due to potent **vasoconstriction** reducing blood flow to the glands.
    *   Produces a thick, highly viscous saliva that is dense in mucin and salivary amylase.

#### 2. Reflex Control of Salivation
Salivary responses to food and environmental cues occur in distinct phases governed by specific neural reflexes:

*   **Unconditioned Reflex (Innate):** Initiated by the physical presence of food in the mouth cavity, mechanical stimulation (such as chewing), and gustatory input. Sour tastes (acids) are exceptionally strong stimuli, capable of increasing secretion 8 to 20 times above the basal rate. Smooth objects (like a pebble) strongly stimulate secretion, whereas rough objects cause less salivation and can occasionally inhibit it.
*   **Conditioned Reflex (Cephalic Phase):** A learned response triggered by the anticipation, sight, smell, or thought of food. This requires cortical integration and was classically demonstrated by Pavlov's dog experiments.
*   **Gastrointestinal Reflex:** Reflex salivation occurs in response to irritating foods in the stomach or upper small intestine, or during bouts of nausea. The swallowed saliva aids the gastrointestinal tract by diluting and neutralizing the offending gastric irritants.

#### 3. Cellular Signaling Summary in Salivary Glands

| Autonomic Branch | Primary Neurotransmitter | Primary Receptors | Intracellular Second Messenger | Secretion Characteristics |
| :--- | :--- | :--- | :--- | :--- |
| **Parasympathetic** | Acetylcholine (ACh), Substance P | Muscarinic | **↑ Ca²⁺** | High volume, watery, less amylase, highly electrolyte-rich |
| **Sympathetic** | Norepinephrine (NE), Vasoactive Intestinal Polypeptide (VIP) | β-adrenergic | **↑ cAMP** | Low volume, thick, highly viscous, protein and amylase-rich |

> [!warning] Diagram Alert
> Schematic flowchart illustrating the neural reflex arcs for salivation. It should highlight afferent taste and smell stimuli activating the solitary tract nucleus, leading to parasympathetic efferent outflow via the facial nerve (CN VII) and glossopharyngeal nerve (CN IX) to the major salivary glands.

*Mnemonic for Salivary Gland Innervation:*
**"P-O-G"** and **"S-S-F"**
*   **P**arotid gland $\rightarrow$ **O**tic ganglion $\rightarrow$ **G**lossopharyngeal nerve
*   **S**ubmandibular/**S**ublingual glands $\rightarrow$ **S**ubmandibular ganglion $\rightarrow$ **F**acial nerve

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
