---
status: pending
tags: []
subject: Physiology
topic: Gastric Secretion
up: 625
---

# Oxyntic Glands

The oxyntic glands (also known as gastric glands or acid-forming glands) are specialized deep tubular structures that secrete the majority of the components found in gastric juice. 

### Location and Structure
*   **Location:** Found in the mucosal lining of the proximal 80% of the stomach, specifically within the fundus and the body of the stomach.
*   **Structure:** They are tubular and straight glands consisting of an opening called the isthmus, a **neck**, a **body**, and a **base**. Several of these glands open into a common chamber known as a gastric pit, which then empties onto the surface of the gastric mucosa.

> [!warning] Diagram Alert
> anatomical structure of a gastric oxyntic gland showing the gastric pit, isthmus, neck, body, base, and the specific locations of mucous neck cells, parietal cells, chief cells, and enteroendocrine cells

### Cell Types of the Oxyntic Gland

The oxyntic glands are composed of several distinct functional cell types that contribute to the digestive and protective functions of the stomach.

| Cell Type | Location within Gland | Primary Secretions | Function |
| :--- | :--- | :--- | :--- |
| **Mucous Neck Cells** | Neck region | Mucus, [[Bicarbonate Buffer\|Bicarbonate]] | Protects the gastric epithelium from acidic damage and mechanical excoriation. |
| **[[Parietal Cells]]** (Oxyntic Cells) | Isthmus, neck, and mainly the body | Hydrochloric acid (HCl), [[Vitamin B12\|Intrinsic factor]] | Sterilizes the meal, provides acidic pH for [[pepsin]] activation; essential for [[Vitamin B12]] absorption. |
| **[[Chief Cells]]** (Peptic Cells) | Base of the gland | Pepsinogen, Gastric lipase | Inactive precursor to pepsin (initiates protein digestion); begins lipid digestion. |
| **Enterochromaffin-like cells** (ECL cells) | Deeper regions of the gland | [[Histamine]] | Paracrine stimulation of parietal cells to secrete hydrochloric acid. |
| **D cells** | Antral and oxyntic regions | [[Somatostatin]] | Paracrine inhibition of gastric acid secretion. |

---

### Detailed Focus: Parietal Cells (Oxyntic Cells)
These are highly specialized cells tasked with secreting concentrated acid against a massive concentration gradient (over a million-fold, bringing luminal pH down to ~1.0).

**Morphology:**
*   **Resting State:** Characterized by an extensive intracellular network of tubulovesicles containing the proton pump enzyme (**H+,K+-ATPase**). 
*   **Active State:** Upon stimulation (by histamine, [[acetylcholine]], or [[gastrin]]), the tubulovesicles fuse with invaginations of the apical membrane called **secretory canaliculi**. Microvilli project into the canaliculi, massively increasing the apical surface area and positioning the H+,K+-ATPase pumps to secrete acid directly into the gastric lumen.

**Mechanism of Hydrochloric Acid (HCl) Secretion:**
1.  Inside the parietal cell, water ($H_2O$) dissociates into $H^+$ and $OH^-$.
2.  The apical **H+,K+-ATPase** actively pumps $H^+$ out of the cell into the gastric lumen in exchange for $K^+$ entering the cell.
3.  The enzyme **carbonic anhydrase** catalyzes the reaction of $CO_2$ with the remaining $OH^-$ to form **bicarbonate** ($HCO_3^-$).
4.  $HCO_3^-$ is transported out of the basolateral membrane into the bloodstream in exchange for **chloride** ($Cl^-$) entering the cell (creating the postprandial alkaline tide).
5.  $Cl^-$ diffuses across the cell and exits through apical chloride channels into the gastric lumen, combining with $H^+$ to form **hydrochloric acid** (HCl).
6.  $K^+$ continuously recycles back into the lumen via apical potassium channels to maintain the pump's activity.

> [!warning] Diagram Alert
> mechanism of HCl secretion by the parietal cell highlighting the H+/K+ ATPase pump, carbonic anhydrase activity, basolateral Cl-/HCO3- exchanger, and apical ion channels

**Secretion of Intrinsic Factor:**
*   The parietal cell is the sole source of intrinsic factor, a glycoprotein essential for the absorption of Vitamin B12 (cobalamin) in the terminal ileum.
*   *Clinical Correlation:* Chronic destruction of parietal cells (e.g., in autoimmune gastritis) leads to a lack of intrinsic factor, resulting in [[pernicious anemia]] (a type of [[megaloblastic anemia]]) and subacute combined degeneration of spinal cord.

---

### Detailed Focus: Chief Cells (Peptic Cells)
*   Located predominantly at the base of the oxyntic glands.
*   Secrete **pepsinogen**, an inactive zymogen.
*   Once released into the highly acidic environment of the gastric lumen (pH 1.8 to 3.5), pepsinogen is rapidly cleaved into the active endopeptidase, **pepsin**, which initiates protein digestion.
*   Also secrete **gastric lipase**, contributing to the early digestion of dietary triglycerides.

---

### Detailed Focus: Enteroendocrine Cells
These cells regulate the activity of the oxyntic glands via paracrine and endocrine signaling.
*   **Enterochromaffin-like cells (ECL cells):** Also known as mast-like cells, they secrete **histamine** in response to gastrin and acetylcholine. Histamine binds to $H_2$ receptors on parietal cells, potently stimulating gastric acid secretion via the [[Adenylyl Cyclase-cAMP System|cAMP]] pathway.
*   **D cells:** Secrete **somatostatin**, which acts as a major inhibitory feedback signal, suppressing the release of gastrin, histamine, and directly inhibiting parietal cell acid secretion.

---

### Mnemonics

*   **To remember the cells and their primary secretions:**
    *   *"**C**hiefs prefer **P**epsi"* $\rightarrow$ **C**hief cells secrete **P**epsinogen.
    *   *"**P**arietals pump **P**rotons"* $\rightarrow$ **P**arietal cells secrete **P**rotons ($H^+$/HCl).
    *   *"**E**very **C**ool **L**eader Has a plan"* $\rightarrow$ **ECL** cells secrete **H**istamine.

*   **To remember the receptors stimulating the Parietal Cell:**
    *   ***HAG*** (like an old witch stirring a pot of acid) $\rightarrow$ **H**istamine ($H_2$), **A**cetylcholine ($M_3$), **G**astrin ($CCK_B$).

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
