---
status: pending
tags: []
subject: Physiology
topic: Gi Motility
up: 670
---

# Enteric Motor Neurons

Enteric motor neurons are the specialized efferent nerves that innervate the smooth muscles of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (GIT). They serve as the final common pathway for the output of information from both the [[autonomic nervous system]] (ANS) and the intrinsic [[enteric nervous system]] (ENS) to the target muscle cells.

#### Structural Characteristics
Unlike typical somatic motor nerves, enteric motor neurons possess unique structural and functional properties for neurotransmission:
*   **Absence of Traditional Synapses:** They do not form regular neuromuscular junctions. 
*   **Diffuse Release Mechanism:** Instead of releasing neurotransmitters solely at the axon terminal, these motor axons possess multiple swellings known as varicosities distributed along the length of the axon.
*   **Propagation:** During the propagation of an [[action potential]], the neurotransmitter is released from these varicosities and diffuses across the interstitial space to reach the adjacent smooth muscle cells or interstitial cells of Cajal.

> [!warning] Diagram Alert
> organization of enteric motor neurons showing varicosities along axons releasing neurotransmitters diffusely onto surrounding smooth muscle cells

#### Classification of Enteric Motor Neurons
Based on their physiological effects and target tissues, these neurons are broadly classified into three categories:

**1. Excitatory Motor Neurons**
*   **Function:** Stimulate the contraction of gastrointestinal smooth muscle, facilitating processes like [[peristalsis]] and [[segmentation]].
*   **Location:** The cell bodies of these neurons are primarily located in the myenteric plexus (Auerbach's plexus).
*   **Primary Neurotransmitters:** [[Acetylcholine]] and substance P.

**2. Inhibitory Motor Neurons**
*   **Function:** Induce relaxation of the gastrointestinal smooth muscle, which is crucial for the receiving segments during peristalsis and for sphincter relaxation.
*   **Primary Neurotransmitters:** [[Catecholamines]], [[adenosine triphosphate]] (ATP), vasoactive intestinal polypeptide (VIP), and [[nitric oxide]] (NO).

**3. Secretomotor Neurons**
*   **Function:** Stimulate the glandular and epithelial cells to increase the secretion of water, [[Normal maintenance fluid and electrolyte requirements|electrolytes]], and mucous into the GI lumen.
*   **Location:** The cell bodies of secretomotor neurons are predominantly located in the submucosal plexus (Meissner's plexus).

#### Summary of Neurotransmitters in GI Motility

| Neuron Type | Primary Neurotransmitters Released | Primary Physiological Effect |
| :--- | :--- | :--- |
| **Excitatory** | Acetylcholine, Substance P | Smooth muscle contraction, increased motility |
| **Inhibitory** | Nitric oxide (NO), Vasoactive intestinal polypeptide (VIP), [[Adenosine Triphosphate\|ATP]], Catecholamines | Smooth muscle relaxation, sphincter opening |

> **Mnemonic for GI Neurotransmitters:**
> *   **Excitatory:** "**A**ction **S**tarts **P**ropulsion" -> **A**cetylcholine & **S**ubstance **P**.
> *   **Inhibitory:** "**N**o **A**ction, **V**ery **C**alm" -> **N**O, **A**TP, **V**IP, **C**atecholamines.
> *   **Plexus Location:** **M**yenteric = **M**otility (Muscle); **S**ubmucosal = **S**ecretion.

#### Clinical and Applied Physiology
*   **Allergic Reactions and Stress:** Stimulation of secretomotor neurons can trigger the release of [[histamine]] during localized allergic reactions in the gut. During periods of severe stress, this hyperstimulation can lead to excessive fluid and electrolyte release, resulting in neurogenic secretory diarrhea.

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
