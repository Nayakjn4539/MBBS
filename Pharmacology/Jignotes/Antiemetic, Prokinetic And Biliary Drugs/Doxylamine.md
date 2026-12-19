---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 796
---

# Doxylamine

### Classification and Core Properties

Doxylamine is a first-generation H1 antihistamine that acts as a central nervous system depressant. It is widely recognized for its dual functionality in clinical pharmacology: acting both as a potent sleep-inducing agent and as an effective antiemetic.

### Mechanism of Action 

The pharmacological efficacy of doxylamine is primarily driven by its interaction with central and peripheral receptors:
*   **H1 Receptor Antagonism**: It competitively blocks [[histamine]] at H1 receptors.
*   **CNS Penetration**: Because of its highly lipophilic nature, doxylamine readily crosses the Blood-Brain Barrier to penetrate the [[central nervous system]] (CNS). 
*   **Antiemetic Action**: The central emesis center is situated in the lateral reticular formation of the medulla oblongata. It coordinates the vomiting reflex by receiving inputs from multiple sites, including the chemoreceptor trigger zone (CTZ) and the [[nucleus of the solitary tract]] (NTS). The nucleus of the solitary tract is particularly rich in [[Histamine#Histamine Receptors|histamine receptors]]. By blocking these central histamine pathways, doxylamine and other H1 receptor antagonists suppress the emetic signals reaching the emesis center.

> [!warning] Diagram Alert
> A physiological flowchart showing the central emesis center in the medulla receiving afferent inputs from the CTZ, vestibular apparatus, and NTS, specifically highlighting the rich density of H1 receptors in the NTS where doxylamine exerts its pharmacological blockade to prevent vomiting.

### Clinical Uses

**1. Nausea and Vomiting (Antiemetic)**
Many H1 receptor antagonists, including doxylamine, exhibit clinically useful antiemetic activity. By dampening the reflex pathways in the brainstem, it helps mitigate the sensation of nausea and the motor reflex of emesis. 

*(Note: The following specific clinical application is not from your sources and you may want to independently verify it: In modern obstetric practice, doxylamine is most famously combined with [[Vitamin B6|pyridoxine]] (Vitamin B6) as a first-line, FDA-approved pharmacological treatment for nausea and vomiting of pregnancy, commonly known as morning sickness.)*

**2. Sedation and Insomnia**
Because it effectively penetrates the central nervous system, doxylamine produces significant [[sedation]]. It is frequently utilized as an active ingredient in over-the-counter sedative-hypnotic drugs to relieve transient insomnia.

### Pharmacological Profile Summary

| Feature | Description |
| :--- | :--- |
| **Drug Class** | First-generation H1 antihistamine |
| **Target Receptors** | Central and peripheral H1 receptors |
| **Key Brain Regions Affected** | Nucleus of the solitary tract (NTS), emesis center |
| **Primary Clinical Effects** | Sedation, antiemetic activity |
| **Barrier Permeability** | Highly permeable to the blood-brain barrier |

### Adverse Effects

The primary adverse effects of doxylamine are an extension of its mechanism of action:
*   **Central Nervous System Depression**: The most prominent untoward effect is marked sedation, which can manifest as excessive drowsiness or impaired cognitive and motor function.
*   **Anticholinergic Effects**: Like most first-generation antihistamines, it causes non-selective blockade resulting in typical antimuscarinic symptoms (e.g., dry mouth, blurred vision, urinary retention), although its primary defining adverse effect remains its profound central sedation.

### Memory Aid / Mnemonic

To remember the core pharmacological properties of **DOXY**lamine:
*   **D**epresses the CNS (major cause of sedation).
*   **O**ffsets nausea (acts on the nucleus of the solitary tract).
*   **X**-crosses the blood-brain barrier easily (highly lipophilic).
*   **Y**awns (widely used as a hypnotic for insomnia).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
