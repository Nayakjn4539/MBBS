---
status: pending
tags: []
subject: Physiology
topic: Intestinal Secretion
up: 658
---

# Intestinal Endocrine Cells

### **General Characteristics of Intestinal Endocrine Cells**
*   **Location**: Scattered among the epithelial cells in the [[intestinal mucosa]], specifically within the villi and [[crypts of Lieberkühn]] throughout the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. They are most heavily populated in the proximal small bowel (such as the [[Parts of GI System|duodenum]] and jejunum) [i],[i].
*   **Morphology**: Typical enteroendocrine cells possess a characteristic flask-shaped structure [i]. They have a broad basolateral base containing numerous secretory granules where hormones are stored, and a narrow apical end [i]. 
*   **Apical Surface**: The narrow apex features [[microvilli]] that project directly into the intestinal lumen. These microvilli act as sensors that monitor the chemical and physical composition (e.g., nutrients, pH, osmolality) of the luminal chyme [i].

### **Histological Classification**
Based on their specific microscopic appearances, staining properties, and historical discoveries, intestinal endocrine cells are broadly referred to by several names:
*   **Kulchitsky cells**: Named after the scientist who first described them [i].
*   **Enterochromaffin cells**: Named due to their structural and chemical resemblance to the chromaffin cells of the [[adrenal medulla]]. These cells characteristically synthesize and secrete [[serotonin]] [i],[i].
*   **Argentaffin cells**: Named because their intracytoplasmic secretory granules have an affinity to readily take up silver stains [i].

### **Specific Enteroendocrine Cells and Their Secretions**
The intestinal mucosa contains more than 15 types of hormone-secreting enteroendocrine cells. Many of these secrete only one primary hormone and are identified by specific letters [i]. 

| Cell Type | Primary Location | Hormone Secreted | Major Functions / Stimulus |
| :--- | :--- | :--- | :--- |
| **I cells** | Duodenum, Jejunum | [[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK) | Stimulated by luminal fatty acids and peptides. Causes gallbladder contraction, stimulates pancreatic enzyme secretion, and delays [[gastric emptying]] [i],[i]. |
| **S cells** | Upper small intestine | [[Secretin]] | Stimulated by highly acidic chyme. Promotes bicarbonate and water secretion from pancreatic duct cells to neutralize acid [i],[i]. |
| **K cells** | Small intestine | [[Gastric Inhibitory Peptide]] (GIP) | Stimulated by glucose and fats. Stimulates [[insulin]] secretion from the [[pancreas]] (acting as an incretin) and inhibits gastric acid secretion [i],[i]. |
| **L cells** | Distal ileum, Colon | Glucagon-like peptide-1 (GLP-1), [[Peptide YY]] (PYY), Enteroglucagon | Stimulated by nutrients. GLP-1 is a potent incretin. PYY inhibits gastric emptying and intestinal motility (the "ileal brake") [i],[i]. |
| **Mo cells (or M cells)** | Stomach, Small intestine, Colon | [[Motilin]] | Regulates the [[migrating motor complex]] (MMC) during fasting periods to stimulate coordinated intestinal motility [i],[i]. |
| **D cells** | Stomach, Small intestine, Pancreatic islets | [[Somatostatin]] | Acts primarily as a universal inhibitory paracrine hormone, suppressing the release of most other gastrointestinal hormones [i],[i]. |

*Mnemonic to remember the major upper small intestine cells and their hormones:*
**I** **C**an **S**ee **S**ecretin, **K**eeping **G**IP
*   **I** cells $\rightarrow$ **C**CK
*   **S** cells $\rightarrow$ **S**ecretin
*   **K** cells $\rightarrow$ **G**IP

### **Mechanisms of Action**
*   **[[Endocrine Signaling]]**: Hormones released from the basolateral granules of the enteroendocrine cells enter the local mucosal capillary bed, travel through the portal circulation, and reach distant target organs (e.g., pancreas, gallbladder, stomach) to exert their physiological effects [i],[i].
*   **[[Paracrine Signaling]]**: Several regulatory peptides, such as somatostatin, diffuse locally through the [[Chemical acid-base buffer systems|interstitial fluid]] to exert inhibitory or modulatory effects on neighboring absorptive enterocytes, smooth muscle cells, or other nearby endocrine cells without ever entering the systemic circulation [i]. 

> [!warning] Diagram Alert
> diagram showing a flask-shaped enteroendocrine cell situated between regular absorptive enterocytes, with microvilli at its apical surface interacting with luminal nutrients, and secretory granules at its broad basolateral surface releasing hormones into the underlying capillary network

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
