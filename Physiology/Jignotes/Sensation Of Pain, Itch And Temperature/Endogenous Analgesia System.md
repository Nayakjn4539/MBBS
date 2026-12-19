---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1178
---

# Endogenous Analgesia System

### Anatomy of the Endogenous Analgesia System

The Endogenous Analgesia System is a highly organized, descending control system in the [[central nervous system]] that suppresses the transmission of excessive pain signals. This system effectively blocks nociceptive information before it can be relayed to the brain for conscious perception.

The descending pathway consists of three major hierarchical components:
1. **Upper Level (Midbrain):** The periaqueductal gray (PAG) and periventricular areas of the mesencephalon and upper pons.
2. **Middle Level (Medulla/Pons):** The nucleus raphe magnus (a midline nucleus in the lower pons and upper medulla) and the rostral ventromedial medulla (RVM), which includes the nucleus reticularis paragigantocellularis. Additionally, the locus coeruleus in the pons contributes to this level.
3. **Lower Level (Spinal Cord):** A pain inhibitory complex located in the dorsal horn of the spinal cord, where the initial gating of pain transmission occurs.

> [!warning] Diagram Alert
> schematic illustration of the descending pathways involved in pain control showing the periaqueductal gray projecting to the nucleus raphe magnus and rostral ventromedial medulla which then project to the dorsal horn of the spinal cord.

### Key Neurotransmitters and Neuromodulators

The Endogenous Analgesia System utilizes a variety of specific neurotransmitters to modulate and inhibit the transmission of pain impulses. 

| Neurotransmitter | Primary Source in Analgesia Pathway | Action / Target |
| :--- | :--- | :--- |
| **Enkephalin** | Periaqueductal gray, dorsal horn interneurons | Binds to [[opioid receptors]] to inhibit nociceptive transmission. |
| **[[Serotonin]]** | Nucleus raphe magnus | Descends to the dorsal horn to stimulate local enkephalin-containing interneurons. |
| **[[Norepinephrine]]** | Locus coeruleus, rostral ventromedial medulla | Descends to the spinal cord to inhibit pain pathways directly and interact with endogenous opioids. |
| **Endorphins** | Hypothalamus, [[pituitary gland]] | Act systemically and centrally on opioid receptors as potent [[Teratology and prescribing in pregnancy#Analgesics\|analgesics]]. |
| **Dynorphin** | Widely distributed in the central nervous system | Endogenous opioid peptide acting on kappa opioid receptors. |

*Mnemonic to remember the pathway: **P**ain **R**elief **S**tarts **D**ownward (* **P**AG $\rightarrow$ **R**aphe magnus $\rightarrow$ **S**erotonin $\rightarrow$ **D**orsal horn *).*

### Mechanism of Analgesia (Synaptic Gating)

The suppression of pain signals relies on a complex interplay of excitation, inhibition, and disinhibition at multiple levels of the neuraxis:

#### 1. Disinhibition in the Brainstem
Neurons within the periaqueductal gray and rostral ventromedial medulla are normally kept in a tonically inactive state by local GABAergic interneurons. When endogenous opioids (or exogenous opiate drugs) bind to opioid receptors on these interneurons, they inhibit the release of [[Gamma-Aminobutyric Acid|GABA]]. This *disinhibition* excites the projection neurons of the descending analgesic pathway.

#### 2. Activation of Dorsal Horn Interneurons
The disinhibited brainstem neurons send serotonergic projections and catecholaminergic projections down the dorsolateral columns of the spinal cord to the dorsal horn. Here, serotonin and norepinephrine excite local enkephalin-containing interneurons.

#### 3. Presynaptic and Postsynaptic Inhibition
The stimulated local interneurons release enkephalins, which block incoming type C and type Aδ pain fibers through two distinct mechanisms:
*   **Presynaptic Inhibition:** Enkephalins bind to presynaptic opioid receptors on the terminals of the incoming nociceptive afferent fibers. This leads to a decrease in calcium influx, which severely reduces the release of the excitatory neurotransmitter glutamate and the neuropeptide substance P. 
*   **Postsynaptic Inhibition:** Enkephalins also bind to postsynaptic opioid receptors on the dendrites of the spinothalamic tract projection neurons. This activates a potassium conductance that hyperpolarizes the dorsal horn neuron, decreasing the amplitude of any excitatory postsynaptic potential and making the neuron highly inexcitable.

### Stress-Induced Analgesia

During periods of extreme physical or emotional stress—such as on a battlefield, following a severe accident, or during a predator attack—an individual may feel little to no pain despite massive tissue damage. This phenomenon is known as stress-induced analgesia.

*   **Opioid and Non-Opioid Mechanisms:** Severe stress profoundly activates the descending Endogenous Analgesia System via both opioid-dependent pathways and non-opioid pathways.
*   **Role of Endogenous Cannabinoids:** Molecules such as anandamide and 2-arachidonoylglycerol are rapidly synthesized in response to massive calcium influx and bind to CB1 receptors and CB2 receptors. Activation of CB2 receptors on microglia notably reduces the [[Termination of Acute Inflammatory Response|inflammatory response]] and exerts a powerful analgesic effect.
*   **Amygdala Involvement:** The release of norepinephrine in the [[amygdala]]—a core structure in the [[limbic system]] mediating motivational-affective responses—also actively suppresses pain perception during high-stress encounters.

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
