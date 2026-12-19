---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 923
---

# Delta Cells

### Delta Cells of the Endocrine Pancreas

Delta cells (also known as D cells or $\delta$ cells) are a specialized subset of endocrine cells located within the [[Islets of Langerhans]] of the endocrine pancreas. They play a crucial regulatory role in metabolic and gastrointestinal homeostasis, primarily acting as the "brakes" of the endocrine system and [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 

#### Anatomical and Histological Organization
*   **Proportion:** Delta cells constitute a small minority of the total islet cell mass, typically outnumbered by the predominant [[Beta cells]] (60–75%) and [[Alpha cells]] (20%).
*   **Location:** They are generally scattered among the Alpha cells and Beta cells, often found toward the outer rim or periphery of the pancreatic islets.

> [!warning] Diagram Alert
> Microscopic structure of the Islets of Langerhans highlighting the central Beta cells and peripheral Alpha and Delta cells

#### Secretory Products
The primary hormone secreted by Delta cells is [[somatostatin]].
*   Somatostatin is synthesized from a single mRNA but undergoes tissue-specific post-translational processing.
*   **Structural Forms:** It exists in two biologically active polypeptide forms:
    *   **SS 14:** A 14-amino-acid polypeptide.
    *   **SS 28:** A 28-amino-acid polypeptide (more active than SS 14 specifically in inhibiting insulin secretion).

#### Mechanisms of Action
Somatostatin exerts its effects by binding to specific somatostatin receptors (SSTRs), which are a family of five G-protein coupled receptors (SSTR1 through SSTR5). 
*   **Intracellular Signaling:** These receptors inhibit adenylyl cyclase, leading to a decrease in intracellular cyclic AMP (cAMP) and alterations in other intracellular messenger systems.
*   **Receptor Specificity:** The inhibition of insulin secretion by the [[pancreas]] is primarily mediated via the SSTR5 receptor.

#### Physiological Actions
The overarching theme of somatostatin is **inhibition**. It acts primarily in a paracrine fashion (locally within the pancreatic islets) as well as via peripheral blood as a circulating hormone.

| Target Organ/System | Major Physiological Actions | Mechanism / Consequence |
| :--- | :--- | :--- |
| **Endocrine Pancreas** | Inhibits [[insulin]] secretion<br>Inhibits [[glucagon]] secretion<br>Inhibits [[pancreatic polypeptide]] secretion | Acts locally via paracrine signaling to prevent rapid exhaustion of nutrients and modulate the actions of major metabolic hormones. |
| **Stomach** | Decreases gastric acid secretion<br>Slows [[gastric emptying]] | Delays the delivery and digestion of nutrients to the small intestine. |
| **[[Bilirubin Metabolism\|Gallbladder]]** | Inhibits gallbladder contraction | Achieved by inhibiting the secretion of [[cholecystokinin]] (CCK). |

> **Mnemonic:** Remember **Somatostatin Stops Secretions**. It universally puts the brakes on both endocrine (insulin, glucagon) and exocrine/GI processes.

#### Regulation of Somatostatin Secretion
The secretion of somatostatin by Delta cells is stimulated by many of the exact same factors that trigger insulin secretion, ensuring that its inhibitory paracrine effect limits excessive or runaway metabolic responses.

**Stimulators of Secretion:**
1.  **[[Glucose]]:** Elevated plasma glucose levels.
2.  **[[Amino acids]]:** Increased plasma levels, particularly [[arginine]] and [[leucine]].
3.  **Gastrointestinal Hormones:** Specially stimulated by cholecystokinin (CCK).

#### Applied Physiology: Somatostatinoma
A [[Neuroendocrine Neoplasms#Somatostatinoma|somatostatinoma]] is a rare, somatostatin-secreting tumor of the endocrine pancreas (or sometimes the duodenum) that leads to chronic hypersecretion of somatostatin. The clinical features perfectly mirror the exaggerated physiological actions of the hormone:

*   **[[Diabetes Mellitus]] / Hyperglycemia:** Caused by the profound and constant inhibition of insulin secretion.
*   **Dyspepsia:** Indigestion resulting from the extreme slowing of gastric emptying and diminished gastric acid secretion.
*   **[[Cholelithiasis|Gallstones]] (Cholelithiasis):** Precipitated by biliary stasis, which occurs because somatostatin inhibits cholecystokinin (CCK) secretion, preventing normal gallbladder contraction and emptying.
*   **Treatment:** Surgical removal of the tumor typically reverses the hyperglycemia and other associated metabolic abnormalities.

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
