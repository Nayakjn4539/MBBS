---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Taste
up: 1499
---

# Taste Receptor Cells

### Anatomy and Location of Taste Receptors
The sense of taste (gustation) is mediated by specialized [[chemoreceptors]] housed within receptor organs called **[[taste buds]]**. 
* Humans possess approximately 5,000 to 10,000 taste buds, located primarily on the dorsal surface of the [[tongue]], as well as in the mucosa of the soft palate, [[epiglottis]], and [[pharynx]].
* On the tongue, taste buds are localized within specific anatomical structures known as **[[lingual papillae]]**:
  * **Fungiform papillae**: Rounded, mushroom-shaped structures most numerous near the tip of the tongue. Each contains up to 5 taste buds, mostly situated at the top.
  * **Circumvallate papillae**: Large, prominent structures arranged in a V-shaped trough at the posterior base of the tongue. Each contains up to 100 taste buds along its sides.
  * **Foliate papillae**: Located at the posterior lateral edges of the tongue. Each contains up to 100 taste buds.
  * *Note*: **Filiform papillae** are small, conical, threadlike structures covering the dorsum of the tongue that provide friction but **do not** contain taste buds.

### Structure of the Taste Bud
> [!warning] Diagram Alert
> anatomical structure of a taste bud showing basal cells supporting cells gustatory receptor cells with microvilli and the taste pore

Each oval-shaped taste bud is approximately 70 µm high and 50 µm in diameter, containing a cluster of 50 to 150 cells. These cells are categorized into three distinct functional types:

| Cell Type | Description | Primary Function |
| :--- | :--- | :--- |
| **Gustatory receptor cells** (Taste cells) | Modified epithelial cells spanning from the base to the apical pore. Divided morphologically into dark cells (Type I), light cells (Type II), and intermediate cells (Type III). | Detect chemical stimuli (tastants) and transmit signals to primary afferent neurons. |
| **Supporting cells** (Sustentacular cells) | Epithelial cells interspersed among the receptor cells. | Provide structural support and appropriate molecular/ionic environment; lack afferent synaptic connections. |
| **Basal cells** | Undifferentiated [[Haematopoetic Stem cell transplantation\|stem cells]] located at the periphery and base of the taste bud. | Undergo mitosis to continuously replace aging or damaged gustatory receptor cells. |

### Characteristics of Gustatory Receptor Cells
* **Apical Surface and Transduction:** The apical ends of the receptor cells contain **[[microvilli]]** (taste hairs) that project into a small opening called the **taste pore** (gustatory pore). Tastants dissolved in saliva enter this pore to interact with specific receptor proteins on the microvilli.
* **Basal Surface and Synapses:** Unlike olfactory cells, gustatory receptor cells are not primary afferent neurons. Instead, their basal ends form synapses with the nerve endings of primary **afferent nerve fibers**. Upon stimulation, increased intracellular calcium triggers the exocytosis of neurotransmitters (such as **glutamate**) into the [[synaptic cleft]].
* **Tight junctions:** The apical regions of the receptor and supporting cells are joined by tight junctions, ensuring that only the microvilli come into direct contact with the fluids of the oral cavity.

### Lifespan, Regeneration, and Trophic Dependence
* **Rapid Turnover:** Gustatory receptor cells are subject to harsh environmental conditions and possess a short lifespan of only about **10 days**.
* **Continuous Replenishment:** As old receptor cells degenerate, they are constantly replaced through the differentiation and proliferation of **basal cells**. During this turnover, old synaptic connections degrade and new functional synapses are formed with the afferent nerve fibers.
* **Trophic Effect:** The survival of taste buds is strictly dependent on their sensory innervation. If the sensory nerve supplying a taste bud is sectioned, the entire taste bud degenerates. When the nerve regenerates, new taste buds reform near the nerve endings, driven by growth factors released by the nerve terminals.

### Innervation Patterns
* **Convergence and Divergence:** Each taste bud is richly innervated by approximately 50 afferent nerve fibers. Conversely, each individual afferent nerve fiber receives input from an average of 5 taste buds.
* **Cranial Nerve Pathways:** 
  * **Chorda tympani** (branch of the [[facial nerve]], CN VII): Innervates the anterior two-thirds of the tongue (via fungiform papillae).
  * **[[Glossopharyngeal nerve]]** (CN IX): Innervates the posterior one-third of the tongue (via circumvallate papillae and foliate papillae).
  * **Vagus nerve** (CN X): Innervates a small number of taste buds located in the pharynx, epiglottis, and upper esophagus.

**Mnemonic:**
To easily remember which papillae contain taste buds and which do not:
**"Fun Circus Fools Feel nothing!"**
* **Fun** = **Fungiform papillae** (Has taste buds)
* **Circus** = **Circumvallate papillae** (Has taste buds)
* **Fools** = **Foliate papillae** (Has taste buds)
* **Feel nothing** = **Filiform papillae** (NO taste buds)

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
