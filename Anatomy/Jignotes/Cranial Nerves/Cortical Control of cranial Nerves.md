---
status: pending
tags: []
subject: Anatomy
topic: Cranial Nerves
up: 1030
---
### Cortical Control of Cranial Nerves

Voluntary and cortical control of the motor functions of the cranial nerves is mediated via the corticonuclear tract (also known as the corticobulbar tract). This pathway represents the cranial equivalent of the corticospinal tract, conveying motor commands from the cerebral cortex to the motor nuclei of the cranial nerves located within the brainstem.

#### Pathway of the Corticonuclear Tract
*   **Origin:** The fibers arise from the pyramidal cells of the primary motor cortex (lower part of the precentral gyrus) and the secondary motor cortex.
*   **Descent:** The axons descend through the corona radiata and converge to pass through the **genu** of the [[internal capsule]].
*   **Brainstem Entry:** The fibers pass into the midbrain within the *crus cerebri* and continue their descent through the pons and medulla oblongata.
*   **Termination:** Fibers terminate either directly on the lower motor neurons within the cranial nerve motor nuclei or indirectly via internuncial neurons (which is more common).

> [!warning] Diagram Alert
> Pathway of the corticonuclear tract showing bilateral innervation to most cranial nerve nuclei, and specific contralateral innervation to the lower facial and genioglossus nuclei

#### General Rule of Bilateral Innervation
As a fundamental anatomical and clinical rule, **most cranial nerve motor nuclei receive bilateral corticonuclear connections** (fibers from *both* the right and left cerebral hemispheres). 

*   **Clinical Significance:** Because of this bilateral cortical representation, a unilateral lesion in the upper motor neuron (UMN) pathway (e.g., a unilateral stroke affecting the cerebral cortex or internal capsule) will **not** produce clinically obvious paralysis in the muscles of the eye, muscles of mastication, muscles of the pharynx, larynx, or the upper muscles of facial expression. The intact contralateral hemisphere successfully compensates to maintain function.

#### The Crucial Exceptions: Contralateral Control
There are two major and highly tested exceptions to the bilateral innervation rule. These specific muscular groups receive corticonuclear fibers **only from the opposite (contralateral) cerebral hemisphere**.

| Cranial Nerve | Specific Nucleus / Muscle Affected | Cortical Innervation Pattern | Effect of Unilateral UMN Lesion |
| :--- | :--- | :--- | :--- |
| **Facial Nerve (CN VII)** | Lower portion of the facial nucleus (supplies muscles of the **lower part of the face**) | *Contralateral only* | Contralateral paralysis of the lower half of the face (sagging corner of mouth). |
| **Facial Nerve (CN VII)** | Upper portion of the facial nucleus (supplies frontalis and orbicularis oculi) | *Bilateral* | Normal movement of the upper face (can still wrinkle forehead and close eyes tightly). |
| **Hypoglossal Nerve (CN XII)** | Portion of the hypoglossal nucleus supplying the **[[genioglossus muscle]]** | *Contralateral only* | Contralateral weakness of the genioglossus. Tongue deviates *towards* the paralyzed (contralateral) side upon protrusion. |

*Mnemonic for the exceptions:* **L**ower **F**ace and **G**enioglossus are **L**eft **F**or **G**ood (They rely *only* on the crossed hemisphere; if it dies, they are left for good).

#### Clinical Applied Anatomy: UMN vs. LMN Lesions

**Facial Nerve Lesions:**
*   **Supranuclear (UMN) Lesion:** A lesion above the facial nucleus (e.g., internal capsule stroke) produces spastic paralysis of only the *contralateral lower half of the face*. The patient can still wrinkle their forehead because the upper face motor neurons receive bilateral supply.
*   **Nuclear/Infranuclear (LMN) Lesion (Bell's Palsy):** A lesion at the facial nucleus or the nerve itself produces flaccid paralysis of the *entire ipsilateral half of the face* (both upper and lower parts). 

**Hypoglossal Nerve Lesions:**
*   **Supranuclear (UMN) Lesion:** Causes contralateral weakness of the genioglossus muscle. When the patient is asked to protrude their tongue, the intact ipsilateral genioglossus pushes the tongue, causing it to deviate *towards the contralateral (weak) side* (away from the brain lesion). There is no severe atrophy or fasciculation.
*   **Nuclear/Infranuclear (LMN) Lesion:** Causes ipsilateral weakness of the tongue muscles. Upon protrusion, the tongue deviates *towards the ipsilateral (lesioned) side*. Over time, the affected side of the tongue will show pronounced wasting (atrophy) and fasciculations. 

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
