---
status: pending
tags: []
subject: Physiology
topic: Hypothalamus And Hypothalamo-Pituitary Axis
up: 838
---

# Growth Hormone-Releasing Hormone

### Growth Hormone-Releasing Hormone (GHRH)

#### Source and Structure
* **Origin:** Secreted primarily by the parvocellular neurons whose cell bodies are located in the [[arcuate nucleus]] of the Adrenal Gland.
* **Chemical Nature:** It is a polypeptide hormone consisting of 44 [[amino acids]] with an amidated C-terminus.
* **Family:** GHRH structurally belongs to the vasoactive intestinal polypeptide (VIP)/[[secretin]]/[[glucagon]] hormone family. 

#### Transport and Target
* **Transport:** Synthesized in the hypothalamus, GHRH is released from nerve terminals into the median eminence. It enters the primary capillary plexus and travels via the hypothalamo-hypophyseal portal vessels directly to the anterior pituitary gland.
* **Target Cells:** GHRH exclusively targets the somatotrophs (acidophilic cells), which constitute about 50% of the secretory cells in the anterior pituitary.

#### Mechanism of Action
> [!warning] Diagram Alert
> Intracellular signaling pathway of GHRH acting on a somatotroph via the cAMP second messenger system
* **Receptor Binding:** GHRH binds to a specific [[G Proteins|G-protein coupled receptor]] located on the cell membrane of somatotrophs.
* **Second Messenger System:** Receptor activation stimulates the adenylate cyclase-cyclic AMP pathway. 
* **Intracellular Events:** The resulting increase in intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] activates protein kinase A (PKA). This leads to an influx of calcium ions, promoting the exocytosis of secretory granules that contain [[Growth Hormone]] (GH). 

#### Physiological Functions
1. **Stimulation of GH Release:** Rapidly provokes the pulsatile secretion of stored Growth Hormone into the systemic circulation.
2. **Gene Expression:** Promotes the transcription of the GH gene, thereby stimulating the *synthesis* of new Growth Hormone in the anterior pituitary.
3. **Cellular Trophism:** Exerts a trophic (growth-promoting) effect on somatotrophs, maintaining their structural and functional integrity.

#### Regulation of GHRH Secretion
The secretion of GHRH is carefully orchestrated by neural inputs and a classic negative feedback loop. 

| Stimulatory Factors | Inhibitory Factors |
| :--- | :--- |
| **[[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia\|Hypoglycemia]]** (acute drop in blood glucose) | **[[Diabetes Mellitus\|Hyperglycemia]]** (elevated blood glucose) |
| **Fasting** / Starvation / Protein depletion | **[[Somatostatin]]** (Growth hormone-inhibiting hormone) |
| **Stress** (physical trauma, fever, surgery, or psychological) | **Growth Hormone** (short-loop negative feedback) |
| **Exercise** | **Insulin-like growth factor-I** (IGF-I) (long-loop negative feedback) |
| **Deep Sleep** (stages 3 and 4 of slow-wave sleep) | Increased circulating **[[free fatty acids]]** |
| High levels of circulating **amino acids** (e.g., arginine) | **[[Obesity]]** |
| **[[Ghrelin]]** (secreted by the stomach) | **REM sleep** |

> [!warning] Diagram Alert
> Hypothalamo-pituitary-somatotropic axis highlighting the negative feedback loops of GH and IGF-I on GHRH secretion

**Feedback Mechanisms:**
* **Long-loop Feedback:** Growth Hormone stimulates the liver and other peripheral tissues to produce Insulin-like growth factor-I (IGF-I). IGF-I travels through the bloodstream to exert a direct inhibitory action on the release of GHRH from the hypothalamus. It simultaneously stimulates the release of somatostatin (which inhibits GH release directly at the pituitary level).
* **Short-loop Feedback:** Elevated levels of Growth Hormone in the systemic circulation act directly on the hypothalamus to antagonize further GHRH secretion and increase somatostatin release. 

> **Mnemonic:** To remember the major physiologic stimulators of GHRH and GH release, think of **"SASH"**:
> **S**leep (deep/slow-wave)
> **A**mino acids (like arginine)
> **S**tress
> **H**ypoglycemia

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
