---
status: pending
tags: []
subject: Physiology
topic: Descending Pathways Of Cns
up: 1258
---

# Corticobulbar Tract

*Note: Some detailed anatomical pathways, specific cranial nerve targets, and clinical presentations in this response include information from outside of the given sources to provide a comprehensive, exam-ready medical overview. You may want to independently verify that specific external information.*

### Overview of the Corticobulbar Tract
The Corticobulbar Tract (often used interchangeably with corticonuclear tract) is a major descending motor pathway of the [[Central Nervous System]]. 
* **Function:** It conducts impulses from the cortical motor areas directly to the Cranial Nerve Nuclei to mediate the voluntary control of the muscles of the head, face, and neck.
* **Anatomical Relationship:** It descends parallel to the Corticospinal Tract. Because of their close proximity, diseases that affect the Corticospinal Tract typically also affect the Corticobulbar Tract. Consequently, a pure Corticospinal Tract disease is exceptionally rare in humans. 

> [!warning] Diagram Alert
> Schematic drawing showing the origin of the corticobulbar tract in the motor cortex, its descent through the internal capsule, and its bilateral and contralateral terminations at various cranial nerve nuclei in the brainstem

### Origin and Descending Course
* **Origin:** The fibers arise primarily from the face and head representation areas of the [[Primary Motor Cortex]] (the lateral portion of the Motor Homunculus) and supplementary motor areas.
* **Descent:** Fibers pass through the corona radiata and converge at the genu of the Internal Capsule.
* **Termination:** As the tract descends through the Brainstem, it gives off fibers at multiple levels to synapse on the motor nuclei located in the Midbrain, Pons, and Medulla. Furthermore, the tract also influences the activities of Extrapyramidal Systems.

### Innervation Patterns 
Unlike the Corticospinal Tract, which predominantly decussates to supply the contralateral body, the Corticobulbar Tract generally provides **bilateral innervation** to most Cranial Nerve Nuclei. This bilateral safety mechanism ensures that a unilateral brain lesion does not completely paralyze vital functions like swallowing or chewing. 

**Important Exceptions (Predominantly Contralateral Innervation):**
1. **[[Facial Nerve]] (CN VII) - Lower Face:** The neurons in the Facial Nucleus that control the *lower half* of the face receive input **only** from the contralateral Motor Cortex. (Neurons controlling the upper face receive bilateral input).
2. **[[Hypoglossal Nerve]] (CN XII):** The motor neurons controlling the genioglossus muscle (responsible for tongue protrusion) receive predominantly contralateral input.

### Target Cranial Nerves
The Corticobulbar Tract directly or indirectly innervates the motor nuclei of the following cranial nerves:
* **CN V ([[Trigeminal Nerve]]):** Controls the muscles of mastication.
* **CN VII (Facial Nerve):** Controls the muscles of facial expression.
* **CN IX ([[Glossopharyngeal Nerve]]) & CN X (Vagus Nerve):** Innervate the nucleus ambiguus to control the muscles of the pharynx and larynx (essential for swallowing and vocalization).
* **CN XI (Accessory Nerve):** Controls the sternocleidomastoid and trapezius muscles.
* **CN XII (Hypoglossal Nerve):** Controls the muscles of the tongue.

*(Note: Voluntary control of extraocular muscles via CN III, IV, and VI is generally mediated by complex gaze centers, such as the Frontal Eye Fields, rather than direct monosynaptic corticobulbar fibers.)*

### Clinical Significance: UMN vs. LMN Lesions
The unique innervation pattern of the Corticobulbar Tract makes clinical examination of the face highly localizing for neurological deficits (such as a [[Stroke and Rheumatic Heart Disease|Stroke]] or Bell's Palsy).

#### Upper Motor Neuron (UMN) Lesion
* **Mechanism:** Damage to the Corticobulbar Tract above the level of the Cranial Nerve Nuclei.
* **Presentation:** Due to bilateral innervation, muscles of the jaw, palate, and larynx are typically spared from severe paralysis.
* **Facial Deficit (Central Facial Palsy):** Results in contralateral paralysis of the **lower face only**. The upper face (forehead) is spared because it receives bilateral cortical input.

#### Lower Motor Neuron (LMN) Lesion
* **Mechanism:** Damage to the Cranial Nerve Nuclei itself or the peripheral Cranial Nerve.
* **Presentation:** Flaccid paralysis of the specific muscles innervated by that nerve on the **ipsilateral side**. 
* **Facial Deficit (Peripheral Facial Palsy):** Results in ipsilateral paralysis of the **entire face** (both upper and lower halves cannot move).

| Feature | UMN Lesion (e.g., Stroke) | LMN Lesion (e.g., Bell's Palsy) |
| :--- | :--- | :--- |
| **Site of Damage** | Motor Cortex or Corticobulbar Tract | Cranial Nerve Nuclei or peripheral nerve |
| **Laterality of Symptoms** | Contralateral to the lesion | Ipsilateral to the lesion |
| **Lower Face Paralysis** | Yes | Yes |
| **Upper Face (Forehead)** | **Spared** (can wrinkle forehead) | **Paralyzed** (cannot wrinkle forehead) |

> **Mnemonic for Facial Lesions:**
> *"**U**pper Motor Neuron leaves the **U**pper face cute (spared).* 
> *Lower Motor Neuron leaves the entire face mute (paralyzed)."*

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
