---
status: pending
tags: []
subject: Pharmacology
topic: Cholinergic Transmission
up: 68
---

# Functions of Cholinergic Receptors

Cholinergic receptors are the specific regulatory macromolecules that mediate the actions of the [[Neurotransmitter Exocytosis|neurotransmitter]] [[Acetylcholine]] (ACh). They are primarily divided into two broad categories based on their structural features and functional responses: [[Muscarinic receptors]] and [[Nicotinic receptors]]. 

> [!warning] Diagram Alert
> Flowchart showing the classification of cholinergic receptors into muscarinic (M1-M5) and nicotinic (Nm, Nn) types with their primary physiological locations and signaling pathways

#### Muscarinic Receptors
Muscarinic receptors are [[G Proteins|G protein-coupled receptors]] (GPCRs). They generally produce slower cellular responses that can be either excitatory or inhibitory. Five distinct subtypes (M1 to M5) have been identified, each encoded by a different gene and displaying tissue-specific distribution.

> **Mnemonic for Muscarinic Receptors:**
> * **M1**: *1 Brain, 1 Stomach* (CNS and Gastric glands)
> * **M2**: *2 beating Atria* (Heart)
> * **M3**: *3 Secretions & Spasms* (Exocrine glands, Smooth muscle, and Endothelium)

**1. M1 Receptor (Neural)**
*   **Location:** Abundant in the [[central nervous system]] (especially the cerebral cortex, [[hippocampus]], and striatum), autonomic ganglia, enteric nerves, and gastric glands.
*   **Cellular Mechanism:** Couples to Gq protein, activating the phospholipase C (PLC) pathway to generate inositol trisphosphate (IP3) and diacylglycerol (DAG), increasing intracellular [[calcium]].
*   **Functions:** 
    *   Mediates gastric acid secretion and histamine release.
    *   Responsible for depolarization and generating the late excitatory postsynaptic potential (EPSP) in autonomic ganglia.
    *   Plays a major role in higher cognitive functions including learning, memory, and motor activity.

**2. M2 Receptor (Cardiac)**
*   **Location:** Predominantly found in the [[heart]] (specifically the SA node, AV node, and atrium), the CNS, and acting as presynaptic autoreceptors on cholinergic nerve terminals.
*   **Cellular Mechanism:** Couples to Gi/Go protein, inhibiting adenylyl cyclase to decrease [[Adenylyl Cyclase-cAMP System|cAMP]] levels, increasing potassium conductance (leading to hyperpolarization), and decreasing calcium conductance.
*   **Functions:** 
    *   **Cardiac inhibition:** Causes [[bradycardia]] (decreased rate of impulse generation at the SA node), reduced conduction velocity through the AV node, and a slight decrease in myocardial contractility.
    *   **Autoregulation:** Presynaptic M2 receptors inhibit the further release of Acetylcholine from nerve endings.
    *   Mediates tremor and [[analgesia]] in the CNS.

**3. M3 Receptor (Glandular/Smooth Muscle)**
*   **Location:** Widely distributed in [[Cholinergic Drugs|exocrine glands]] ([[salivary glands]], sweat glands, gastric glands), visceral smooth muscle ([[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], [[urinary bladder]], airways, eye), and vascular endothelium.
*   **Cellular Mechanism:** Couples to Gq protein, stimulating the PLC-IP3-Ca2+-PKC pathway to elevate intracellular calcium.
*   **Functions:** 
    *   **Smooth Muscle Contraction:** Induces bronchoconstriction, bladder detrusor contraction (promoting urination), increased GI motility, and miosis via contraction of the circular muscle of the [[iris]].
    *   **Glandular Secretion:** Potently stimulates salivation, lacrimation, and [[Sweating Mechanism|sweating]].
    *   **Vasodilation:** Acts on [[Mechanisms maintining Fluidity of Blood|endothelial cells]] to trigger the release of [[nitric oxide]] (NO), causing relaxation of underlying vascular smooth muscle and a subsequent fall in [[blood pressure]].

**4. M4 Receptor and M5 Receptor**
*   **Location and Function:** These receptors are primarily restricted to specific regions of the CNS.
*   **M4:** Couples to Gi/Go and is involved in the regulation of locomotion.
*   **M5:** Couples to Gq, located prominently in the [[substantia nigra]]; it facilitates [[Dopamine Precursor - Levodopa|dopamine]] release and mediates drug-seeking behavior and reward pathways.

| Receptor Subtype | Primary Location | G-Protein Coupling | Major Functional Responses |
| :--- | :--- | :--- | :--- |
| **M1** | CNS, gastric glands, autonomic ganglia | Gq | Cognitive function, gastric acid secretion, ganglionic depolarization |
| **M2** | Heart (SA/AV nodes), presynaptic terminals | Gi / Go | Bradycardia, slowed AV conduction, inhibition of [[Cholinergic Transmission\|ACh]] release |
| **M3** | Exocrine glands, smooth muscle, [[Mechanisms maintining Fluidity of Blood\|endothelium]] | Gq | Glandular secretion, [[smooth muscle contraction]], vasodilation (via NO) |
| **M4** | CNS (striatum) | Gi / Go | Modulation of locomotion |
| **M5** | CNS (substantia nigra) | Gq | Facilitation of dopamine release, mediation of reward |

#### Nicotinic Receptors
Nicotinic receptors are ligand-gated ion channels that form a pentameric structure around a central pore. Their activation by Acetylcholine causes a rapid (millisecond) increase in cellular permeability to sodium ions (Na+) and potassium ions (K+), leading to immediate depolarization and cellular excitation. 

**1. Nm Receptor (Muscle type)**
*   **Location:** Found postsynaptically at the skeletal neuromuscular junction (motor end plate).
*   **Functions:** Binding of ACh triggers rapid end-plate depolarization, initiating an [[action potential]] that results in skeletal muscle contraction. 

**2. Nn Receptor (Neuronal/Ganglion type)**
*   **Location:** Located on postganglionic neurons within autonomic ganglia (both sympathetic and parasympathetic), the [[adrenal medulla]], and widely throughout the CNS.
*   **Functions:** 
    *   **Autonomic Ganglia:** Mediates fast [[excitatory postsynaptic potentials]] (EPSP) causing postganglionic nerve firing.
    *   **Adrenal Medulla:** Stimulates the secretion of [[catecholamines]] ([[epinephrine]] and [[norepinephrine]]) into the bloodstream.
    *   **CNS:** Responsible for pre- and postsynaptic excitation, playing a role in arousal, learning, and the rewarding effects of [[nicotine]].

| Receptor Subtype | Primary Location | Cellular Mechanism | Major Functional Responses |
| :--- | :--- | :--- | :--- |
| **Nm** | Skeletal neuromuscular junction | Ligand-gated cation channel | Skeletal muscle contraction |
| **Nn** | Autonomic ganglia, adrenal medulla, CNS | Ligand-gated cation channel | Ganglionic transmission, catecholamine release, CNS excitation |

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
