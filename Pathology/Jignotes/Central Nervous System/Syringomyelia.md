---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1029
---

# Syringomyelia

The provided sources do not contain detailed information about syringomyelia; the terms "syringomyelia," "syringobulbia," "syringomyelocele," and "syrinx" only appear in the index of the texts. Therefore, the following comprehensive overview is drawn from outside medical knowledge to address your query, and you may want to independently verify this information. 

**Syringomyelia Overview**

**Definition and Pathogenesis**
Syringomyelia is a chronic, progressive neurodegenerative disorder characterized by the formation of a fluid-filled, tubular cyst—known as a **syrinx**—within the spinal cord. Over time, the syrinx expands and elongates, compressing and destroying adjacent neural tissue.
*   **Congenital (Primary):** Most frequently associated with Arnold-Chiari malformations (particularly Type I), where the cerebellar tonsils herniate downward through the foramen magnum. This anatomical defect disrupts the normal flow of cerebrospinal fluid (CSF), forcing fluid into the spinal cord over time.
*   **Acquired (Secondary):** Can occur as a delayed complication of spinal cord trauma, severe meningitis, arachnoiditis, or intramedullary spinal cord tumors (e.g., ependymomas or hemangioblastomas). These conditions create localized scarring or masses that obstruct the normal flow of CSF.

**Morphology**
*   The syrinx typically forms in the cervical region of the spinal cord, but it can extend downward into the thoracic spine or upward into the brainstem (a condition specifically termed **syringobulbia**).
*   The cystic cavity usually originates near the central canal and initially expands anteriorly into the anterior white commissure.
*   Microscopically, the cavity is bordered by a dense layer of reactive gliosis (proliferating astrocytes) rather than true ependymal cells. This distinguishes it from hydromyelia, which is a simple, non-destructive dilation of the central canal lined by ependyma.

**Clinical Features**
The clinical presentation correlates directly with the specific spinal cord tracts compressed by the expanding syrinx:
*   **Sensory Loss:** The earliest and most classic sign is a "cape-like" bilateral loss of pain and temperature sensation across the upper extremities, shoulders, and upper back. This occurs because the syrinx first destroys the crossing fibers of the **spinothalamic tract** (the pathway that carries pain and temperature sensation) at the anterior white commissure.
*   **Preserved Sensation:** Importantly, the function of the **dorsal column-medial lemniscus tract**—which is responsible for pressure, touch, vibration, and proprioception—is characteristically spared until very late in the disease process. This creates a phenomenon known as "dissociated sensory loss."
*   **Motor Deficits:** As the syrinx expands further anteriorly into the anterior motor horns of the spinal cord, it damages lower motor neurons, causing flaccid paralysis, muscle atrophy, and weakness in the hands and arms. If the syrinx expands laterally into the **lateral corticospinal tract** (which controls voluntary movement), it can cause upper motor neuron signs, such as spastic paresis in the lower extremities.
*   **Autonomic Dysfunction:** If the syrinx extends laterally to involve the **hypothalamospinal tract** at the lower cervical and upper thoracic levels, it can disrupt sympathetic input to the face. This can result in Horner's syndrome, characterized by drooping eyelids, constricted pupils, and decreased sweating on the affected side of the face.

**Diagnosis and Treatment**
*   **Diagnosis:** Magnetic Resonance Imaging (MRI) of the spine and brain (often with contrast) is the gold standard for directly visualizing the syrinx and identifying any underlying structural abnormalities (like Chiari malformations or tumors).
*   **Treatment:** Management is typically surgical. The goal is to halt the progression of neurological damage by restoring normal CSF flow and decompressing the spinal cord. Procedures may include suboccipital decompression (for Chiari-associated cases) or direct placement of a shunt into the syrinx to drain the fluid.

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
