---
status: pending
tags: []
subject: Pharmacology
topic: Serotonin (5-Hydroxytryptamine)
up: 131
---

# Pharmacological actions of 5-Hydroxytryptamine

### Pharmacological Actions of 5-Hydroxytryptamine (Serotonin)

[[Serotonin|5-Hydroxytryptamine]] (5-HT), commonly known as Serotonin, is a potent [[biogenic amine]] and [[Neurotransmitter Exocytosis\|neurotransmitter]] that functions extensively in both the [[central nervous system]] (CNS) and the peripheral tissues. Approximately 95% of the body's serotonin is located in the periphery, primarily within the enterochromaffin cells of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and stored in [[platelets]]. It is synthesized from the essential amino acid [[Tryptophan]].

> [!warning] Diagram Alert
> Flowchart illustrating the synthesis of serotonin from tryptophan, highlighting the enzymes tryptophan hydroxylase and aromatic L-amino acid decarboxylase, followed by its vesicular storage, release, and termination via MAO

#### 1. Cardiovascular System
The effects of 5-HT on the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] are highly complex due to the presence of multiple receptor subtypes on both vascular smooth muscle and the endothelium:
*   **Vasoconstriction:** 5-HT is a potent vasoconstrictor of most splanchnic, renal, pulmonary, and cerebral [[blood vessels]]. This action is primarily mediated by 5-HT2A receptors. 
*   **Vasodilation:** In certain vascular beds, such as those in skeletal muscle and the heart, 5-HT can cause vasodilation. This occurs via the stimulation of 5-HT1 receptors and 5-HT2B receptors on the vascular endothelium, which leads to the release of [[nitric oxide]] (NO). 
*   **Heart Rate and Blood Pressure:** Intravenous administration of 5-HT typically elicits a triphasic blood pressure response. It initially causes a transient drop in blood pressure and reflex [[bradycardia]] (the *Bezold-Jarisch reflex*) due to the stimulation of vagal afferent nerve fibers expressing 5-HT3 receptors in the heart and lungs. This is often followed by a brief pressor phase (due to widespread vasoconstriction) and a prolonged depressor phase (due to skeletal muscle vasodilation). 

#### 2. Gastrointestinal Tract (GIT)
The [[enteric nervous system]] relies heavily on 5-HT as a local hormone and transmitter:
*   **Increased Motility:** 5-HT powerfully stimulates gastrointestinal smooth muscle contraction and enhances [[peristalsis]]. This prokinetic effect is primarily mediated through the activation of 5-HT4 receptors located on enteric neurons.
*   **Emesis (Nausea and Vomiting):** 5-HT plays a central role in the emetic reflex. Excessive release of 5-HT in the gut wall (e.g., following chemotherapy or radiation) stimulates 5-HT3 receptors on local vagal afferents and in the chemoreceptor trigger zone (CTZ) of the medulla oblongata, leading to severe nausea and vomiting. 
*   **Secretion:** 5-HT generally inhibits gastric acid secretion while stimulating mucus production.

#### 3. Central Nervous System (CNS)
In the brain, serotonergic neurons originate mainly from the raphe nuclei in the brainstem and project diffusely throughout the brain and spinal cord. 5-HT regulates a vast array of high-level physiological and behavioral functions:
*   **Mood and Behavior:** 5-HT is heavily involved in mood regulation, anxiety, and aggression. Drugs that enhance 5-HT levels (e.g., [[selective serotonin reuptake inhibitors]]) are foundational in treating depression and anxiety disorders. These effects are largely tied to 5-HT1A receptors.
*   **Sleep and Temperature:** It plays a regulatory role in the sleep-wake cycle and body temperature regulation. 
*   **Appetite:** Activation of 5-HT2C receptors in the CNS leads to a reduction in appetite (anorexigenic effect).
*   **Pain Perception:** Descending serotonergic pathways to the spinal cord are involved in the modulation and inhibition of nociceptive transmission (pain signals).

#### 4. Platelets and Blood
*   **Storage and Aggregation:** Platelets do not synthesize 5-HT but actively take it up from the circulation via a high-affinity transport system and store it in dense granules. 
*   Upon activation (e.g., vascular injury), platelets release 5-HT, which acts on 5-HT2A receptors to induce platelet shape changes and promote weak platelet aggregation.

#### 5. Peripheral Nerve Endings
*   **Pain and Itch:** 5-HT strongly stimulates nociceptive sensory neurons via 5-HT3 receptors. Local subcutaneous or intradermal injection of 5-HT causes intense pain and pruritus (itching).
*   **Autonomic Modulation:** 5-HT can inhibit the release of [[norepinephrine]] from peripheral adrenergic neurons.

#### 6. Other Smooth Muscles
*   **Respiratory System:** 5-HT induces mild contraction of bronchial smooth muscle. In pathological states like [[asthma]], 5-HT2 receptor activation can contribute to bronchoconstriction.
*   **Uterus:** It stimulates the contraction of uterine smooth muscle.

---

### Mnemonic for CNS Functions of Serotonin
To remember the core physiological functions regulated by Serotonin in the brain, use the mnemonic **SAMPLET**:
*   **S** - **S**leep-wake cycle
*   **A** - **A**ppetite regulation
*   **M** - **M**ood and behavior
*   **P** - **P**ain perception
*   **L** - **L**earning and cognitive function
*   **E** - **E**mesis (Vomiting)
*   **T** - **T**emperature regulation

---

### Summary of Major 5-HT Receptors and Associated Actions

| Receptor Subtype | Main Locations | Pharmacological Response / Action |
| :--- | :--- | :--- |
| **5-HT1 (1A, 1B, 1D)** | Brain, Cranial blood vessels | Central inhibition, regulation of mood/sleep (1A); Constriction of cranial blood vessels (1B/1D - target of [[Triptans]] for migraine). |
| **5-HT2 (2A, 2B, 2C)** | Smooth muscle, Platelets, Brain | Contraction of vascular/visceral smooth muscle, platelet aggregation (2A); Endothelium-dependent vasodilation (2B); Appetite reduction (2C). |
| **5-HT3** | Enteric nervous system, Area postrema (CTZ), Sensory nerves | Neuronal excitation (ligand-gated ion channel); Triggers emesis, pain, and autonomic reflexes. |
| **5-HT4** | Gastrointestinal tract, Brain | Neuronal excitation; Increases gastrointestinal motility and stimulates peristalsis. |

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
