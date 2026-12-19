---
status: pending
tags: []
subject: Physiology
topic: Gastrointestinal Hormones
up: 614
---


# Vasoactive Intestinal Peptide (VIP)

### Basic Characteristics
*   **Structure:** Vasoactive Intestinal Peptide is a polypeptide composed of 28 amino acid residues.
*   **Classification:** Although it enters the bloodstream and has endocrine properties, it acts primarily as a [[Neurotransmitter Exocytosis|neurotransmitter]] or neurocrine because it is predominantly found in the nerve fibers of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and the [[central nervous system]]. 
*   **Half-life:** It is rapidly metabolized, having a very short half-life of approximately 2 minutes in the [[blood]].

### Sources of Secretion
*   **Gastrointestinal Tract:** Secreted by the mucosal cells of the entire digestive tract, from the stomach down to the colon, with the highest concentration of secretion occurring in the colon.
*   **Nervous System:** Widely distributed in enteric nerves, various autonomic nerves, and specific areas of the brain.
*   **Co-localization:** In many neurons, VIP co-exists with the neurotransmitter [[acetylcholine]]. 

### Mechanism of Action
*   VIP exerts its effects on target cells by binding to specific membrane receptors (VIP receptors).
*   Upon binding, it functions via the adenylate cyclase pathway, elevating the intracellular concentration of [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System|cAMP]]).

> [!warning] Diagram Alert
> flowchart showing the synthesis release and multi organ physiological effects of vasoactive intestinal peptide

### Physiological Actions
The actions of VIP are widespread and overlap with both the gastrointestinal and cardiovascular systems. 

| Target Organ/System | Physiological Effect |
| :--- | :--- |
| **Small and Large Intestine** | Markedly stimulates [[intestinal secretion]] rich in [[Normal maintenance fluid and electrolyte requirements\|electrolytes]] and water. |
| **Gastrointestinal Smooth Muscle** | Decreases overall gastrointestinal motility and relaxes intestinal smooth muscle, including the [[lower esophageal sphincter]] and the sphincter of Oddi. |
| **Stomach** | Powerfully inhibits gastric acid secretion. |
| **Salivary Glands** | Potentiates the action of acetylcholine to increase the flow of saliva. |
| **Cardiovascular System** | Acts as a potent stimulator of vasodilation in peripheral blood vessels, leading to a decrease in [[blood pressure]]. |

### Applied Physiology: VIPoma
A VIPoma is an endocrine tumor (most commonly found in the [[pancreas]]) that continuously hypersecretes Vasoactive Intestinal Peptide. 

**Key Clinical Features:**
1.  **Profuse Watery Diarrhea:** Due to the massive and unchecked stimulation of electrolyte secretion and fluid secretion in the intestine.
2.  **Hypotension:** Driven by the severe systemic vasodilation caused by high circulating levels of VIP.

### Mnemonic for VIP Functions
To easily remember the core functions of **V.I.P.**, think of what the letters stand for:
*   **V** = **V**asodilation (Relaxes [[blood vessels]] & lowers blood pressure)
*   **I** = **I**ntestinal Secretion (Stimulates water & electrolytes, causing diarrhea in excess)
*   **P** = **P**aralyzes smooth muscle (Relaxes gastrointestinal sphincters & decreases motility)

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
