---
status: pending
tags: []
subject: Anatomy
topic: Oesophagus
up: 492
---

# Oesophageal Plexus

### Definition and Location
The oesophageal plexus is an intricate network of autonomic nerve fibers surrounding the oesophagus. It is primarily responsible for coordinating the peristaltic movements and glandular secretions required for the effective transit of a food bolus from the [[pharynx]] to the [[stomach]]. The innervation of the oesophagus consists of both an **extrinsic component** (fibers originating outside the gastrointestinal tract) and an **intrinsic component** (the [[enteric nervous system]] embedded within the esophageal wall).

> [!warning] Diagram Alert
> diagram illustrating the left and right vagus nerves descending to form the anterior and posterior oesophageal plexuses around the thoracic oesophagus

### Extrinsic Innervation

The external aspect of the oesophageal plexus is formed by the intertwining of parasympathetic and sympathetic nerve fibers.

#### Parasympathetic Contribution
*   **Origin:** The parasympathetic innervation is primarily derived from the left and right vagus nerves (Cranial Nerve X).
*   **Formation:** As the vagus nerves descend into the thorax and pass posterior to the hilum of the lungs, they break up into multiple branches that wrap around the oesophagus to form the oesophageal plexus.
*   **Trunk Formation:** Just above the oesophageal hiatus of the thoracoabdominal diaphragm, the plexus reorganizes into two main trunks:
    *   **Anterior vagal trunk:** Formed predominantly by fibers from the **left vagus nerve**.
    *   **Posterior vagal trunk:** Formed predominantly by fibers from the **right vagus nerve**.
*   **Function:** Stimulates smooth muscle contraction (peristalsis) and promotes glandular secretions. It also provides inhibitory signals (via nitrergic neurons) to relax the lower oesophageal sphincter during swallowing.

> **Mnemonic:** **LARP**
> **L**eft vagus becomes **A**nterior vagal trunk
> **R**ight vagus becomes **P**osterior vagal trunk

#### Sympathetic Contribution
*   **Origin:** Sympathetic fibers originate from the T5 to T12 spinal cord segments.
*   **Pathways:** Fibers travel via the sympathetic chain ganglia, the greater splanchnic nerve, and the lesser splanchnic nerve. The upper portion of the oesophagus also receives branches from the cervical sympathetic ganglia.
*   **Function:** Primarily vasomotor (constricts blood vessels) and provides inhibitory control over the intrinsic ganglia. It also carries nociceptive signals (pain sensations).

### Intrinsic Innervation (Enteric Nervous System)

The intrinsic nervous system is embedded directly within the walls of the oesophagus. The extrinsic fibers synapse upon these intrinsic plexuses to modulate their activity. Because the muscle composition of the oesophagus changes from top to bottom (upper 1/3 [[skeletal muscle]], middle 1/3 mixed, lower 1/3 [[smooth muscle]]), the intrinsic plexuses are most prominent in the lower two-thirds.

| Feature | Myenteric plexus (Auerbach's Plexus) | Submucosal plexus (Meissner's Plexus) |
| :--- | :--- | :--- |
| **Location** | Situated in the muscularis externa between the **inner circular** and **outer longitudinal** muscle layers. | Situated in the submucosa, between the muscularis mucosae and the inner circular muscle layer. |
| **Ganglionation**| Highly ganglionated (contains many neuronal cell bodies). | Sparsely ganglionated in the oesophagus compared to the rest of the gastrointestinal tract. |
| **Primary Function**| Regulates **motility** (esophageal peristalsis) and controls the tone of the lower oesophageal sphincter. | Regulates **glandular secretion** (from oesophageal glands) and local blood flow. |

> **Mnemonic:** 
> **A**uerbach’s is for **A**ction (motility)
> **M**eissner’s is for **M**ucus/Moisture (secretions)

### Functional Significance
1. **Primary Peristalsis:** Initiated by the swallowing center in the [[medulla oblongata]], traveling down via the vagus nerves to the myenteric plexus.
2. **Secondary Peristalsis:** A local reflex mediated entirely by the enteric nervous system in response to esophageal distension (e.g., if a food bolus gets stuck).
3. **Sphincter Relaxation:** The intrinsic neurons release neurotransmitters like [[nitric oxide]] and [[vasoactive intestinal peptide]] to ensure the lower oesophageal sphincter relaxes ahead of the descending food bolus.

### Clinical Anatomy & Applied Aspects

*   **[[Achalasia Cardia]]:** A neuromuscular motility disorder characterized by the progressive degeneration and loss of ganglion cells in the myenteric plexus of the distal oesophagus. This leads to a failure of the lower oesophageal sphincter to relax during swallowing and an absence of normal peristalsis, resulting in [[dysphagia]] and severe esophageal dilatation (megaesophagus).
*   **Referred Pain:** The afferent pain fibers from the oesophagus travel alongside sympathetic fibers back to the upper thoracic spinal segments (T1-T4/T5). Since these are the same spinal segments that receive pain fibers from the [[heart]], esophageal pain (like in gastroesophageal reflux disease or esophageal spasm) can closely mimic the chest pain of [[angina pectoris]] or myocardial infarction.
*   **[[Chagas Disease]]:** An infectious disease caused by *Trypanosoma cruzi*, which can destroy the enteric nervous system ganglia, leading to a secondary form of achalasia.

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
