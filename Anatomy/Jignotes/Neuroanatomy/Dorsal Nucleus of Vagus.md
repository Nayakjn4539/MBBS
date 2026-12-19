---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 972
---
# Dorsal Nucleus of Vagus

### Anatomical Position and Location

The **Dorsal Nucleus of Vagus** is a major parasympathetic motor nucleus of the brainstem, playing a vital role in the autonomic control of the thoracic and abdominal viscera. 

*   **Gross Location:** It is located in the [[medulla oblongata]], extending through both its open and closed parts [i].
*   **Surface Landmark:** It lies subjacent to the **vagal triangle (trigone)** in the floor of the [[fourth ventricle]] [i].
*   **Caudal Extent:** It extends caudally as far as the first cervical spinal segment [i].
*   **Relations in the Medulla:** 
    *   *Medial:* Hypoglossal nucleus (separated by the *nucleus intercalatus*) [i].
    *   *Ventrolateral:* [[nucleus of tractus solitarius]] [i].
    *   *Dorsolateral:* Vestibular nuclei [i].
    *   *Ventral:* Nucleus ambiguus (deep within the reticular formation) [i].

> [!warning] Diagram Alert
> Transverse section of the upper medulla oblongata at the level of the olive, showing the floor of the fourth ventricle and the exact topographical arrangement of the cranial nerve nuclei

### Functional Component and Nuclear Column

The dorsal nucleus of the vagus belongs to the **General Visceral Efferent (GVE)** nuclear column [i]. 
*   It is the largest parasympathetic nucleus in the brainstem [i].
*   Approximately 80% of its neurons give rise to preganglionic parasympathetic fibers [i].
*   The remaining cells act as interneurons or project centrally [i].

### Course of Emerging Fibers

1.  **Intramedullary Course:** The axons originating from the multipolar neurons of the dorsal nucleus course ventrolaterally through the reticular formation of the medulla [i].
2.  **Exit from Brainstem:** The fibers emerge from the brainstem in the posterolateral sulcus of the medulla, lying in the groove between the olive and the inferior cerebellar peduncle [i].
3.  **Extracranial Course:** These preganglionic parasympathetic fibers travel via the [[vagus nerve]] (Cranial Nerve X), exit the skull through the jugular foramen, and synapse in the terminal ganglia located within or near the walls of the target viscera [i].

### Target Organs and Distribution

The nucleus supplies secretomotor and motor parasympathetic innervation to the smooth muscles and glands of the respiratory and gastrointestinal systems, as well as the heart [i].

| System | Target Organs Supplied | Functional Effect |
| :--- | :--- | :--- |
| **Cardiovascular** | Heart and great thoracic vessels | Decreases heart rate (bradycardia), decreases force of contraction |
| **Respiratory** | Larynx, trachea, bronchi, lungs | Bronchoconstriction, increases glandular secretion |
| **Gastrointestinal** | Esophagus, stomach, small intestine, liver, gallbladder, pancreas, and large intestine (up to the distal one-third of the transverse colon) | Increases peristalsis, relaxes sphincters, stimulates exocrine glandular secretions |

### Afferent Connections

To modulate autonomic output, the dorsal nucleus of the vagus receives inputs from several higher centers and sensory afferents:
*   **Hypothalamus:** Regulates autonomic functions via descending autonomic pathways [i].
*   **Reticular Formation:** Integrates somatic and visceral reflexes [i].
*   **Nodose Ganglion (Inferior Ganglion of Vagus):** Provides sparse, direct sensory afferents to the dorsal and lateral edges of the dorsal vagal nucleus (and the adjacent nucleus solitarius) for immediate reflex arcs, such as the baroreceptor and chemoreceptor reflexes [i].

### Clinical Anatomy 

*   **Vagal Lesions (Medullary Syndromes):** While often spared in classic Lateral Medullary (Wallenberg) Syndrome, larger brainstem infarcts or space-occupying lesions involving the vagal trigone can damage the dorsal nucleus of the vagus [i]. This results in profound autonomic dysregulation, including resting tachycardia (due to loss of vagal tone to the heart) and severe gastrointestinal motility issues (gastroparesis).
*   **Increased Intracranial Pressure:** Because the nucleus lies immediately beneath the floor of the fourth ventricle, it is highly susceptible to compression from hydrocephalus or ependymal tumors, which can provoke severe nausea, vomiting, and cardiopulmonary instability [i].

### Mnemonic for Vagal Parasympathetic Supply (GVE)

To remember the major organs supplied by the dorsal nucleus of the vagus, use the mnemonic **H-L-A-M** ("**H**eart **L**ungs **A**nd **M**idgut"):
*   **H**eart 
*   **L**ungs (and bronchial tree)
*   **A**limentary tract (Foregut)
*   **M**idgut (Stomach down to the distal 1/3 of the transverse colon)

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
