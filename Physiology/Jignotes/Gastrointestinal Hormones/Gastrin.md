---
status: pending
tags: []
subject: Physiology
topic: Gastrointestinal Hormones
up: 610
---

# Gastrin

**Source of Secretion**
*   **Primary Source:** Secreted mainly by the flask-shaped **G cells** located in the mucosal glands of the **gastric antrum** and the **[[Parts of GI System|duodenum]]**.
*   **Other Sources:** Found in the fetal **[[pancreas]]** and traces are present in the **Adrenal Gland** and **[[pituitary gland]]**.

**Chemistry and Structure**
*   Gastrin is a large polypeptide hormone. 
*   The biologically active forms primarily include **Gastrin-17** (G-17) and **Gastrin-34** (G-34, also known as big gastrin).
*   The entire functional and biological activity of the molecule resides in its **terminal four amino acids**. 
*   It shares structural similarities with **[[cholecystokinin]]** (CCK), with the terminal five amino acids of both hormones being identical.

**Mechanism of Action**
*   **Receptor:** Gastrin binds to the **CCK-2 receptor** (previously known as the CCK-B receptor) on target cells.
*   **Second Messenger:** Binding to the receptor activates membrane **phospholipase C**, leading to an increase in intracellular **inositol triphosphate** (IP3) and a subsequent elevation of cytosolic **[[calcium]]** (Ca²⁺).
*   **Synergism:** Gastrin works synergistically with **[[histamine]]** and **[[acetylcholine]]** to produce a massive amplification in the secretion of **[[Nitric Acid and Hydrochloric Acid|hydrochloric acid]]**.

> [!warning] Diagram Alert
> Flowchart demonstrating the regulation of gastrin secretion from G cells and its signaling pathways on parietal and ECL cells

**Physiological Actions**
1.  **Stimulation of Gastric Acid Secretion:** It acts directly on **[[parietal cells]]** (oxyntic cells) to stimulate the secretion of **hydrochloric acid** (HCl).
2.  **Stimulation of Histamine Release:** It binds to **enterochromaffin-like cells** (ECL cells) in the gastric glands, causing them to release **histamine**, which exerts a strong paracrine stimulation on **parietal cells**. 
3.  **Trophic Action:** It exerts a potent growth-promoting (trophic) effect on the **gastrointestinal mucosa**, maintaining the mucosal integrity of the stomach, small intestine, and large intestine. Elevated levels of gastrin cause ECL cells to increase in both size and number.
4.  **Stimulation of Enzyme Secretion:** It stimulates **[[chief cells]]** (peptic cells) to secrete **pepsinogen**.
5.  **Gastric Motility:** It mildly to moderately enhances the activity of the **pyloric pump**, increasing gastric motor functions and promoting **[[gastric emptying]]**.
6.  **Sphincter Control:** It increases the resting tone of the **[[lower esophageal sphincter]]** (LES), which helps prevent the reflux of acidic gastric contents.

**Mnemonic for Gastrin Actions:** 
**G-A-S-T-R-I-C**
*   **G**astric acid secretion (HCl)
*   **A**mplifies **histamine** release (from ECL cells)
*   **S**phincter tone increased (**lower esophageal sphincter**)
*   **T**rophic action on GI mucosa
*   **R**elease of **pepsinogen**
*   **I**ncreases motility (pyloric pump)
*   **C**holesystokinin-like actions at high doses

**Regulation of Secretion**
The secretion of gastrin is highly regulated by luminal, neural, and bloodborne factors. 

| **Factors Stimulating Gastrin Secretion** | **Factors Inhibiting Gastrin Secretion** |
| :--- | :--- |
| **Luminal:** Products of protein digestion (especially amino acids like **[[phenylalanine]]** and **[[tryptophan]]**) | **Luminal:** Highly acidic gastric contents (pH < 3.0) via autoregulation |
| **Luminal:** Distension of the stomach (activates vagovagal and local reflexes) | **Paracrine:** **[[Somatostatin]]** (released by antral D cells) |
| **Neural:** Increased vagal discharge mediated by **gastrin-releasing peptide** (GRP) | **Bloodborne/Hormonal:** **[[Secretin]]**, **[[gastric inhibitory peptide]]** (GIP), **vasoactive intestinal polypeptide** (VIP), **[[glucagon]]**, and **[[calcitonin]]** |
| **Bloodborne:** **Calcium** and **[[epinephrine]]** | |

*Note on Autoregulation:* When the pH of gastric contents falls below 2.0 to 3.0, **hydrochloric acid** triggers the release of **somatostatin** from D cells, which inhibits the G cells, effectively shutting off gastrin release to protect the stomach from excessive acidity.

**Applied Physiology**
*   **[[Zollinger-Ellison Syndrome]] (Gastrinoma):** A condition caused by a non-alpha, non-beta neuroendocrine tumor (usually located in the **pancreas** or **duodenum**) that secretes excessive amounts of gastrin. This extreme hypergastrinemia causes persistent hypersecretion of acid, leading to severe, refractory **[[peptic ulcer disease]]**, abdominal pain, and diarrhea.
*   **[[Gastric Function Tests#Pentagastrin Test|Pentagastrin Test]]:** Pentagastrin is a synthetic analogue containing the active terminal sequence of natural gastrin. Because gastrin is the most potent stimulator of acid secretion, pentagastrin is administered clinically (subcutaneously) to evaluate the maximal acid output of the stomach's **parietal cell mass**.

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
