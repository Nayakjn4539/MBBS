---
status: pending
tags: []
subject: Physiology
topic: Local Hormones
up: 973
---

# Histamine

### Source and Distribution
Histamine is a prominent local hormone and [[Neurotransmitter Exocytosis|neurotransmitter]] that is widely distributed throughout mammalian tissues. 
*   **Primary cellular sources:** Synthesized, stored, and secreted primarily from mast cells and [[basophils]].
*   **Major tissue reservoirs:** The highest concentrations of histamine are found in the skin, gastric mucosa, [[pituitary gland]], and [[Anantomical development of lungs|lungs]].

### Synthesis and Metabolism
The biological lifespan of histamine is regulated by a straightforward synthesis and degradation pathway.

1.  **Synthesis:** Histamine is synthesized directly from the amino acid [[histidine]] via the action of the enzyme histidine decarboxylase.
2.  **Degradation:** It is initially converted into methylhistamine by the enzyme histamine-N-methyltransferase.
3.  **Final Excretion:** Methylhistamine is subsequently converted into the final inactive metabolite, methyl-imidazole-acetic acid.

> [!warning] Diagram Alert
> Flowchart depicting the synthesis of histamine from histidine via histidine decarboxylase, and its sequential metabolism into methylhistamine and methyl-imidazole-acetic acid

### Histamine Receptors
Histamine exerts its physiological effects by binding to specific [[G Proteins|G protein-coupled receptors]] (GPCRs) located on target tissues. There are three major receptor subtypes:

| Receptor Subtype | Primary Location(s) | Intracellular Mechanism / Second Messenger | Physiological Function |
| :--- | :--- | :--- | :--- |
| **H1 receptors** | Smooth muscle, endothelium, CNS | Attached to phospholipase C; increases IP3 and DAG | Mediates [[inflammation]] and allergy. |
| **H2 receptors** | Gastric mucosa | Increases intracellular [[Adenylyl Cyclase-cAMP System\|cAMP]] | Mediates gastric acid secretion. |
| **H3 receptors** | [[Central Nervous System\|CNS]] (presynaptic membrane) | Inhibits adenylate cyclase (coupled to [[G Proteins\|G proteins]]) | Inhibits the release of histamine and other neurotransmitters. |

### Physiological Actions
The systemic effects of histamine are widespread, primarily impacting hemodynamics, smooth muscle tone, and glandular secretions.

*   **Cardiovascular System (CVS):** Acts as a highly potent vasodilator. This systemic dilation decreases overall [[blood pressure]] (leading to [[Postural Hypotension|hypotension]]) and consequently decreases [[cardiac output]].
*   **Smooth Muscles:** Generally increases the tone of most non-vascular smooth muscles. It prominently causes bronchoconstriction and increases intestinal motility.
*   **Exocrine Secretions:** Acts as a powerful secretagogue. It potently stimulates HCl secretion from the [[parietal cells]] in the stomach. It also potentiates [[salivary secretion]], pancreatic secretion, and [[intestinal secretion]].
*   **Central Nervous System (CNS):** Functions as a key neurotransmitter across various brain regions. Histaminergic fibers help control blood pressure, arousal, alertness, pain perception, sexual behavior, ingestive behavior, and the secretion of [[anterior pituitary hormones]].

> **Mnemonic for Histamine's Major Actions: "BASH"**
> *   **B**lood pressure drop (vasodilation & hypotension)
> *   **A**cid secretion (stimulates gastric HCl secretion)
> *   **S**mooth muscle spasm (bronchoconstriction & increased intestinal motility)
> *   **H**ead/CNS effects (arousal, alertness, and pain)

### Clinical Correlation: Antihistaminic Drugs
Pharmacological blockade of [[Histamine#Histamine Receptors|histamine receptors]] provides immense therapeutic value in managing allergic and gastrointestinal conditions. 

*   **H1 receptor antagonists:** 
    *   *Examples:* Mepyramine and [[promethazine]].
    *   *Clinical Use:* Used widely in the treatment of allergies. They specifically prevent the histamine-induced contractions of smooth muscles in the bronchi and intestine.
*   **[[H2 receptor antagonists]]:**
    *   *Examples:* [[Cimetidine]], [[ranitidine]], and [[famotidine]].
    *   *Clinical Use:* These drugs potently inhibit histamine-induced HCl secretion in the stomach and are frequently prescribed for the treatment of [[peptic ulcer disease]].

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
