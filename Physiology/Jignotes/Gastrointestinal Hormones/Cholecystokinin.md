---
status: pending
tags: []
subject: Physiology
topic: Gastrointestinal Hormones
up: 611
---

# Cholecystokinin

### [[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK)

#### Source and Synthesis
*   **Primary Source:** Secreted by I cells located in the mucosa of the upper small intestine (primarily the [[Parts of GI System|duodenum]] and jejunum). 
*   **Secondary Sources:** Functions as a [[Neurotransmitter Exocytosis|neurotransmitter]] in the cerebral cortex, somatic nerves, enteric nerves, and nerves of the distal ileum and colon.
*   **Structure:** CCK is a polypeptide hormone. It is synthesized as a larger precursor and cleaved into several active forms based on the number of [[amino acids]]: 
    *   **CCK 58, CCK 39, CCK 33, CCK 12, CCK 8, and CCK 4** (carboxyl terminal tetrapeptide).
    *   *Intestinal forms:* The duodenum and jejunum primarily secrete CCK 12 and CCK 8.
    *   *Neural forms:* Enteric nerves and pancreatic nerves mainly secrete CCK 4. The brain primarily utilizes CCK 58 and CCK 8.

#### Stimuli for Secretion
The release of CCK is predominantly triggered by the entry of nutrient-rich chyme into the duodenum. 
*   **Major Stimulators:** [[Fatty acids]], amino acids, and peptides.
*   **Modulators:** Secretion is additionally regulated by luminal releasing factors such as CCK-releasing peptide (CCK-RP) and monitor peptide (secreted by the pancreas), which stimulate the I cells.

> [!warning] Diagram Alert
> Flowchart showing the presence of fatty acids and peptides in the duodenum stimulating I cells to release CCK, traveling via the bloodstream to target the gallbladder, pancreas, and stomach

#### Mechanism of Action and Receptors
CCK exerts its effects by binding to specific [[G Proteins|G protein-coupled receptors]] (GPCRs) on target tissues:
*   **CCK-A receptor (CCK-1):** Highly specific for CCK. Found primarily in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (e.g., pancreatic acinar cells, gallbladder smooth muscle).
*   **CCK-B receptor (CCK-2):** Binds both CCK and [[gastrin]] with high affinity. Found prominently in the brain and stomach.
*   **Intracellular Signaling:** Binding to these receptors activates membrane phospholipase-C, which hydrolyzes phosphatidylinositol bisphosphate into inositol triphosphate (IP3) and diacylglycerol (DAG). IP3 triggers the release of [[calcium]] from the [[endoplasmic reticulum]], drastically increasing cytosolic calcium levels, which drives vesicular exocytosis (e.g., enzyme secretion).

#### Physiological Actions
CCK plays a master regulatory role in coordinating the digestion of fats and proteins. Because of its dual action on the gallbladder and pancreas, it is historically referred to as **cholecystokinin-pancreozymin (CCK-PZ)**.

| Target Organ | Action of CCK | Physiological Significance |
| :--- | :--- | :--- |
| **[[Bilirubin Metabolism\|Gallbladder]]** | Potent contraction of gallbladder smooth muscle. | Acts as a cholagogue, ejecting concentrated [[bile]] into the intestine for the emulsification of dietary fats. |
| **[[Pancreas]]** | Stimulates pancreatic acinar cells. | Induces the secretion of [[pancreatic juice]] that is highly rich in digestive enzymes (e.g., pancreatic lipase, trypsinogen, [[pancreatic amylase]]). Augments the action of [[secretin]] to produce alkaline bicarbonate secretion. |
| **Sphincter of Oddi** | Relaxation of the sphincter. | Allows the expelled bile and pancreatic enzymes to freely flow into the duodenal lumen. |
| **Stomach** | Inhibits gastric motility and gastric acid secretion. | Delays [[gastric emptying]], providing adequate time for the optimal digestion and absorption of [[fats]] in the small intestine. |
| **[[Central Nervous System]]** | Activates vagal afferent pathways to the [[Adrenal Gland\|hypothalamus]]. | Functions as a major satiety hormone, signaling fullness to reduce appetite and inhibit further food intake (short-term regulation of meal size). |

#### Mnemonic for CCK Functions
Remember the **5 S's** of CCK to recall its primary physiological roles:
*   **S**queezes the gallbladder
*   **S**ecretes pancreatic enzymes
*   **S**phincter of Oddi relaxes
*   **S**lows gastric emptying
*   **S**atiety signaled to the brain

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
