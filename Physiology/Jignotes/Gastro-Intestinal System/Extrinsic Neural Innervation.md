---
status: pending
tags: []
subject: Physiology
topic: Gastro-Intestinal System
up: 606
---

# Extrinsic Neural Innervation

### Extrinsic Neural Innervation of the Gastrointestinal System

The [[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal Tract]] (GI tract) is highly regulated by both intrinsic and extrinsic neural networks. The Extrinsic Neural Innervation consists of nerve fibers whose cell bodies reside outside the gut wall, specifically within the [[Central Nervous System]] (CNS). These nerves modulate the activity of the gut's independent "mini-brain," the [[Enteric Nervous System]] (ENS). 

Extrinsic innervation is divided into the Parasympathetic Nervous System and the Sympathetic Nervous System, which generally work in opposition to control gut function.

#### 1. Parasympathetic Innervation
The parasympathetic innervation to the gut acts as the "rest and digest" pathway, generally activating physiological processes. It is anatomically divided into cranial and sacral segments (craniosacral outflow).

*   **Cranial Division (Vagal Outflow):** 
    *   Transmitted primarily via the Vagus Nerve (Cranial Nerve X).
    *   Cell bodies originate in the brainstem, specifically within the dorsal motor nucleus of the vagus and the nucleus ambiguus.
    *   **Innervation territory:** Provides extensive innervation to the esophagus, stomach, gallbladder, [[pancreas]], small intestine, cecum, and the proximal half of the colon.
*   **Sacral Division (Pelvic Outflow):**
    *   Transmitted via the Pelvic Nerves originating from sacral spinal cord segments S2–S4.
    *   **Innervation territory:** Supplies the distal half of the colon, the anorectal region, and other pelvic organs. These fibers are essential for executing defecation reflexes.
*   **Synaptic Organization:** 
    *   Preganglionic neurons are long and project all the way to the gut wall.
    *   They synapse with short postganglionic neurons located directly within the plexuses of the Enteric Nervous System.
    *   This preganglionic-to-postganglionic connection is an obligatory nicotinic synapse mediated by [[acetylcholine]].
*   **Physiological Effects:** 
    *   **Increases** GI motility, GI secretion (acid, enzymes, mucus), and blood flow. 
    *   **Relaxes** GI sphincters (e.g., the sphincter of Oddi) to promote the forward passage of food.

#### 2. Sympathetic Innervation
The sympathetic innervation to the gut serves the "fight or flight" response, shifting energy and resources away from digestion.

*   **Origin:** Preganglionic neurons originate in the spinal cord between segments T5 and L2.
*   **Synaptic Organization:** 
    *   Preganglionic fibers enter the sympathetic chain but mostly pass right through it without synapsing.
    *   They travel via splanchnic nerves to synapse in outlying prevertebral ganglia located in the abdomen.
    *   The major prevertebral ganglia for the GI tract include the celiac ganglion, superior mesenteric ganglion, and inferior mesenteric ganglion.
*   **Postganglionic Projections:** 
    *   Long postganglionic neurons leave the ganglia and follow the path of major [[blood vessels]] to reach all parts of the gut.
    *   They primarily terminate on the cholinergic neurons of the myenteric plexus and submucosal plexus, where they secrete [[norepinephrine]] to inhibit ENS activity.
    *   Some fibers directly innervate blood vessels and glandular structures.
*   **Physiological Effects:** 
    *   **Decreases** GI motility and GI secretion.
    *   **Constricts** GI blood vessels (strong vasoconstriction).
    *   **Contracts** GI sphincters to prevent the transit of luminal contents.

> [!warning] Diagram Alert
> A schematic showing the central origins of the autonomic nervous system. Show the Vagus nerve and Pelvic nerves projecting long preganglionic fibers to the gut wall (Parasympathetic). Next to it, show thoracic and lumbar spinal cord segments sending short preganglionic fibers to the Celiac, Superior Mesenteric, and Inferior Mesenteric ganglia, which then send long postganglionic fibers to the GI tract (Sympathetic).

#### 3. Sensory (Afferent) Innervation
The extrinsic nerves also contain substantial sensory fibers that constantly monitor the environment of the GI tract and relay this information back to the Central Nervous System.

*   **Vagal Afferents:** 
    *   Cell bodies are located in the nodose ganglion. 
    *   Astonishingly, up to 80% of the fibers in the Vagus Nerve are afferent (sensory) rather than efferent (motor).
    *   They detect physiological markers like luminal acidity, nutrient content, osmolality, and degree of smooth muscle stretch.
    *   These signals travel to the nucleus tractus solitarius in the medulla, triggering central reflexes that return via vagal efferents to regulate digestion (e.g., vagovagal reflex).
*   **Spinal Afferents:** 
    *   Cell bodies are located in the dorsal root ganglia.
    *   They travel alongside sympathetic pathways (e.g., splanchnic nerves).
    *   They primarily transmit [[visceral pain]] triggered by excessive distention, muscle spasm, or ischemia.

#### Summary of Autonomic Effects on the GI Tract

| Effector Target | Parasympathetic Action | Sympathetic Action |
| :--- | :--- | :--- |
| **Smooth Muscle (Motility)** | Increases (stimulates peristalsis) | Decreases (inhibits contraction) |
| **GI Sphincters** | Relaxation | Contraction |
| **Glandular Secretion** | Increases (profuse, enzyme-rich) | Decreases (or produces thick, viscous secretion) |
| **Blood Vessels** | Vasodilation (indirectly via increased activity) | Vasoconstriction |

*Note: The parasympathetic system primarily utilizes acetylcholine, whereas the sympathetic system primarily utilizes norepinephrine at the target tissues.*

> **Mnemonic for Sphincter Control:**
> *Sympathetic Squeezes Sphincters.*
> *Parasympathetic Promotes Passage.*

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
