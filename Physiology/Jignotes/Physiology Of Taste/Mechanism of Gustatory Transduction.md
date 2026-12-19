---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Taste
up: 1501
---

# Mechanism of Gustatory Transduction

### General Principles of Gustation
Gustatory transduction is the process by which chemical molecules (tastants) dissolved in saliva are converted into electrical signals within the [[taste buds]]. 
* Tastants enter the taste pore and interact with specific receptors located on the [[microvilli]] of gustatory receptor cells (or taste cells).
* The binding of a tastant alters the membrane potential of the cell, leading to a [[receptor potential]] (depolarization).
* Depolarization results in an influx of calcium ions or release of [[calcium]] from intracellular stores.
* Elevated intracellular calcium triggers the exocytosis of neurotransmitters, primarily glutamate, from the basal end of the receptor cell into the [[synaptic cleft]].
* This generates an [[action potential]] in the associated afferent sensory nerve fibers (branches of the [[facial nerve]], [[glossopharyngeal nerve]], or vagus nerve).

> [!warning] Diagram Alert
> mechanism of gustatory transduction showing ionotropic and metabotropic receptors on a taste bud cell releasing glutamate onto an afferent nerve fiber

### Modality-Specific Transduction Mechanisms
The mechanisms of transduction vary significantly depending on the specific taste modality. They are broadly divided into ionotropic receptors (direct ion channels) and metabotropic receptors ([[G-protein coupled receptors]] or [[G Proteins|GPCRs]]).

#### 1. Salty Taste (Ionotropic)
* **Receptor:** Epithelial sodium channel (ENaC).
* **Mechanism:** The simple entry of sodium ions (Na+) from salty foods through the open ENaC directly depolarizes the cell membrane, generating a receptor potential.

#### 2. Sour Taste (Ionotropic)
* **Receptor:** Epithelial sodium channel (ENaC), hyperpolarization-activated cyclic nucleotide-gated cation channel (HCN), and transient receptor potential channels (TRP channels).
* **Mechanism:** Triggered by protons (H+ ions) from acidic compounds. Protons can enter the cell through the ENaC or block potassium channels (reducing K+ efflux), both of which lead to the depolarization of the cell membrane. 

#### 3. Sweet Taste (Metabotropic)
* **Receptor:** Heterodimer of T1R2 receptor and T1R3 receptor (families of GPCRs).
* **Mechanism:** Sugars and artificial sweeteners bind to the receptor, activating a specific gustatory G-protein called gustducin. This triggers second messenger systems (like [[cyclic AMP]] or inositol triphosphate) that ultimately close potassium channels or open [[Methods of Transport Across cell Membrane|calcium channels]], leading to depolarization and neurotransmitter release.

#### 4. Bitter Taste (Metabotropic)
* **Receptor:** T2R family of GPCRs. 
* **Mechanism:** Bitter substances (often indicating toxic or poisonous compounds) bind to T2R receptors, which activate the G-protein gustducin. This stimulates the phospholipase C pathway, increasing inositol triphosphate (IP3) and releasing intracellular calcium to trigger [[Neurotransmitter Exocytosis|neurotransmitter]] release.

#### 5. Umami Taste (Metabotropic)
* **Receptor:** Heterodimer of T1R1 receptor and T1R3 receptor, as well as a truncated metabotropic glutamate receptor 4 (mGluR4).
* **Mechanism:** Sensed in response to amino acids like L-glutamate (found in meat, cheese, and monosodium glutamate). Activation of these GPCRs initiates G-protein signaling pathways similar to sweet and bitter tastes, mobilizing intracellular calcium to cause neurotransmitter release.

### Summary of Taste Transduction

| Taste Modality | Primary Tastant Example | Receptor Type | Specific Receptors / Channels |
| :--- | :--- | :--- | :--- |
| **Salty** | Sodium chloride | Ionotropic | ENaC |
| **Sour** | Hydrochloric acid, Citric acid | Ionotropic | ENaC, HCN channels, blocked K+ channels |
| **Sweet** | Glucose, Sucrose | Metabotropic | T1R2 receptor + T1R3 receptor |
| **Bitter** | Strychnine, Quinine | Metabotropic | T2R family |
| **Umami** | L-glutamate | Metabotropic | T1R1 receptor + T1R3 receptor, mGluR4 |

### *Mnemonic for Taste Receptors*
To remember which tastes use **GPCRs** (Metabotropic) vs. **Ion Channels** (Ionotropic):
**"The SUB is G-Rated, but Salts & Sours are Ionized!"**
* **S**weet, **U**mami, **B**itter (**SUB**) = **G**-protein coupled receptors (Gustducin).
* **Salts & Sours** = **Ion** channels (direct entry/blockade of Na+, H+, K+).

To remember the T1R receptor combinations for Sweet vs. Umami:
* **Sweet** has **two** "e"s = T1R**2** + T1R3
* **Umami** is #**one** = T1R**1** + T1R3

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
