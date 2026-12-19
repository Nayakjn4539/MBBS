---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1135
---

# Chemoreceptors

### Overview of Chemoreceptors
Chemoreceptors are a specialized type of sensory receptor designed to detect changes in the chemical composition of their local environment and transduce these chemical signals into electrical action potentials for the [[central nervous system]]. They play a critical role in maintaining systemic homeostasis (such as regulating respiration and blood osmolality) and mediating the special senses of taste and smell.

> [!warning] Diagram Alert
> anatomical location and innervation of peripheral and central chemoreceptors in respiratory control

### Classification and Functions of Chemoreceptors

Chemoreceptors are broadly classified based on their anatomical location and the specific chemical stimuli they detect. 

#### 1. Respiratory Chemoreceptors
These receptors monitor arterial blood gases and pH to regulate the rate and depth of ventilation. They are subdivided into central and peripheral groups.

**A. Peripheral Chemoreceptors**
*   **Location:** Found in the carotid bodies (located at the bifurcation of the internal and external carotid arteries) and the aortic bodies (located along the aortic arch).
*   **Stimuli:** Primarily sensitive to decreases in arterial oxygen partial pressure ($PaO_{2}$), but also respond to increases in arterial carbon dioxide ($PaCO_{2}$) and decreases in arterial pH ($H^{+}$ concentration). They produce a robust firing response when $PaO_{2}$ drops below 75 mm Hg.
*   **Cellular Mechanism:** The sensory cells are Type I glomus cells, which are highly vascularized and rich in mitochondria and synaptic vesicles. In response to hypoxia, these cells release neurotransmitters like [[Dopamine Precursor - Levodopa|dopamine]], [[acetylcholine]], and [[norepinephrine]] to stimulate afferent nerve endings.
*   **Innervation:** Signals from the carotid bodies are transmitted via the carotid sinus nerve to the [[glossopharyngeal nerve]] (CN IX). Signals from the aortic bodies are transmitted via the vagus nerve (CN X).

> **Mnemonic for Peripheral Chemoreceptor Innervation:** 
> **"9 Carrots, 10 Apples"**
> Cranial Nerve **9** innervates the **Carot**id bodies.
> Cranial Nerve **10** innervates the **A**ortic bodies.

**B. Central Chemoreceptors**
*   **Location:** Located just below the ventrolateral surface of the medulla oblongata.
*   **Stimuli:** Extremely sensitive to the pH ($H^{+}$ concentration) of the [[cerebrospinal fluid]] (CSF) and brain interstitial fluid. 
*   **Cellular Mechanism:** The Blood-Brain Barrier is relatively impermeable to $H^{+}$ and $HCO_{3}^{-}$, but highly permeable to $CO_{2}$. Arterial $CO_{2}$ diffuses freely into the CSF, where it interacts with water via carbonic anhydrase to form carbonic acid ($H_{2}CO_{3}$). This rapidly dissociates into $H^{+}$ and $HCO_{3}^{-}$. The newly formed $H^{+}$ directly stimulates the chemosensitive area, making [[hypercapnia]] a potent stimulator of respiration.

#### 2. Special Senses Chemoreceptors
These receptors are responsible for our conscious perception of flavor and environmental odors.

**A. Gustatory Receptors (Taste)**
*   **Location:** Chemoreceptor cells are located within [[taste buds]] predominantly on the papillae of the tongue, but also in the palate and pharynx.
*   **Transduction Mechanisms:** Tastants interact with microvilli on the receptor cells.
    *   *Salty and Sour:* Mediated by ion channels. Sodium ($Na^{+}$) and hydrogen ($H^{+}$) ions directly enter the cell (often via the epithelial sodium channel or ENaC), causing depolarization.
    *   *Sweet, Bitter, and Umami:* Mediated by [[G Proteins|G protein-coupled receptors]] (specifically the T1R and T2R families). Binding activates second messengers (like $IP_{3}$) that either open cation channels or trigger $Ca^{2+}$ release from intracellular stores.
*   **Innervation:** Anterior 2/3 of the tongue via the chorda tympani (branch of the [[facial nerve]]); posterior 1/3 via the glossopharyngeal nerve; palate and pharynx via the vagus nerve. All project to the nucleus tractus solitarius in the medulla.

**B. Olfactory Receptors (Smell)**
*   **Location:** Found in the [[olfactory epithelium]] of the nasal cavity.
*   **Mechanism:** Odorants bind to specific G protein-coupled receptors on the cilia of olfactory receptor cells, initiating a cAMP-dependent signaling cascade that depolarizes the neuron.

#### 3. Autonomic and Visceral Chemoreceptors
These receptors monitor systemic metabolic states and blood chemistry to trigger autonomic reflexes.

*   **Hypothalamic Chemoreceptors:** 
    *   *Osmolality:* [[Osmoreceptors]] located in or near the supraoptic nuclei detect changes in body fluid osmolarity to regulate thirst and [[antidiuretic hormone]] secretion.
    *   *Nutrients:* Specific receptors in the Adrenal Gland detect blood levels of glucose, amino acids, and fatty acids to regulate feeding behavior and energy metabolism.
*   **Cardiopulmonary Chemosensitive Receptors:** Unmyelinated vagal C fibers located in the juxtacapillary regions of the alveoli, atria, and ventricles. They are stimulated by exogenous toxins and endogenous mediators (e.g., serotonin, bradykinin) to elicit the Bezold-Jarisch reflex, characterized by profound bradycardia, hypotension, and brief apnea followed by rapid, shallow breathing.
*   **Emetic Chemoreceptors:** The chemoreceptor trigger zone (CTZ) is located in the area postrema on the floor of the fourth ventricle. Because the CTZ sits outside the protective blood-brain barrier, it freely samples the blood for circulating toxins, drugs (like apomorphine), or endogenous emetic substances (e.g., in uremia) and triggers the vomiting reflex.

### Summary Table of Chemoreceptors

| Chemoreceptor Type | Location | Primary Stimuli | Associated Nerve / Pathway |
| :--- | :--- | :--- | :--- |
| **Peripheral Respiratory** | Carotid bodies, Aortic bodies | $\downarrow PaO_{2}$ (major), $\uparrow PaCO_{2}$, $\downarrow pH$ | CN IX (Carotid), CN X (Aortic) |
| **Central Respiratory** | Ventrolateral Medulla oblongata | $\uparrow CO_{2}$ / $\downarrow pH$ in CSF | Synapse with medullary respiratory centers |
| **Gustatory** | Taste buds (tongue, pharynx) | Sweet, Sour, Salty, Bitter, Umami | CN VII, IX, X $\rightarrow$ Nucleus tractus solitarius |
| **Olfactory** | Olfactory epithelium | Environmental odorants | CN I (Olfactory nerve) |
| **Osmoreceptors** | Hypothalamus (Supraoptic nuclei) | Plasma osmolality | Hypothalamic pathways |
| **CTZ (Vomiting)** | Area postrema | Circulating toxins, drugs | Medullary vomiting center |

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
