---
status: pending
tags: []
subject: Physiology
topic: Intestinal Secretion
up: 662
---

# Regulation of Intestinal Secretion

The regulation of intestinal secretion is a highly coordinated process that ensures optimal fluid volume for the digestion and absorption of nutrients. It is primarily controlled by the [[enteric nervous system]], gastrointestinal hormones, and local luminal factors.

> [!warning] Diagram Alert
> flowchart showing neural, hormonal, and local pathways stimulating intestinal epithelial cells to secrete fluid and electrolytes

#### 1. Neural Regulation
Neural control relies heavily on both the extrinsic autonomic nervous system and the intrinsic enteric nervous system.
*   **Parasympathetic Stimulation:** Activation of the vagus nerve markedly increases the secretion of intestinal fluids. 
*   **Intrinsic Enteric Nervous System:** The submucosal plexus (Meissner's plexus) contains the primary secretomotor neurons responsible for regulating fluid transport and local epithelial cell function. 
*   **Neurotransmitters:** [[Acetylcholine]] released from enteric neurons directly acts as a potent secretagogue, stimulating the [[Simple diffusion|epithelial cells]].

#### 2. Hormonal and Paracrine Regulation
A variety of gastrointestinal peptides and local paracrine mediators act on the intestinal mucosa to modulate secretion. 
*   **[[Vasoactive Intestinal Peptide]] (VIP):** This is a major stimulatory neurocrine mediator. It significantly increases the intestinal secretion of [[Normal maintenance fluid and electrolyte requirements|electrolytes]] and water, while simultaneously causing relaxation of intestinal smooth muscle.
*   **[[Prostaglandins]] and [[Serotonin]]:** Both act as local paracrine secretagogues that promote fluid secretion into the lumen. 
*   **[[Peptide YY]]:** Synthesized in the distal ileum and colon, this peptide acts as a negative feedback regulator. It reduces chloride ion secretion and intestinal fluid volume, serving as an "ileal brake" to slow transit and increase nutrient absorption time.

#### 3. Mechanical and Local Luminal Stimuli
*   **Intestinal Distention:** Physical deformation of the [[intestinal mucosa]] and distention of the bowel wall by the chyme mechanically trigger reflex secretion.
*   **Lubrication:** This stretch-induced secretion ensures that the intestinal contents remain appropriately fluid to facilitate smooth passage and adequate mixing with digestive enzymes.

#### 4. Applied Physiology & Clinical Significance
Derangements in the normal regulation of intestinal secretion lead to significant clinical pathologies, most notably severe [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Secretory Diarrhea (e.g., [[Cholera]]):** The cholera toxin irreversibly activates target cells in the intestinal lining. This causes a massive increase in intracellular [[cyclic AMP]] (cAMP) within the [[Absorption of Carbohydrates|enterocytes]], which stimulates the active secretion of bicarbonate ions and chloride ions into the lumen. The osmotic gradient pulls massive amounts of water with it, resulting in profuse watery diarrhea.
*   **VIPoma:** A neuroendocrine tumor that secretes excessive amounts of VIP. Because VIP is a potent stimulator of intestinal secretion, patients present with profound, life-threatening watery diarrhea and [[hypokalemia]].
*   **Neurogenic Secretory Diarrhea:** During acute stress or severe allergic reactions, the stimulation of secretomotor neurons and the local release of [[histamine]] can provoke rapid, neurogenically driven fluid secretion, leading to diarrhea.

---

### Summary of Major Regulators of Intestinal Secretion

| Regulatory Factor | Source | Effect on Intestinal Secretion |
| :--- | :--- | :--- |
| **Vasoactive Intestinal Peptide (VIP)** | Enteric neurons | Strong Stimulation |
| **Acetylcholine** | Vagus nerve, Enteric neurons | Stimulation |
| **Serotonin** | Enterochromaffin cells | Stimulation |
| **Prostaglandins** | Local mucosal cells | Stimulation |
| **Cholera Toxin** | *Vibrio cholerae* bacteria | Massive Pathological Stimulation |
| **Peptide YY** | L-cells in Ileum/Colon | Inhibition |

> **Mnemonic for primary Intestinal Secretagogues:** 
> **VAPS** makes the water flow!
> **V** - **V**IP
> **A** - **A**cetylcholine
> **P** - **P**rostaglandins
> **S** - **S**erotonin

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
