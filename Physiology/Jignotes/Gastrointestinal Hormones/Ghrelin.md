---
status: pending
tags: []
subject: Physiology
topic: Gastrointestinal Hormones
up: 616
---

# Ghrelin

**Overview & Structure**
*   Ghrelin is a 28-[[amino acid]] polypeptide recognized primarily as the body's "hunger hormone".
*   Unlike many local gastrointestinal hormones, it exerts profound systemic effects, particularly concerning the central control of feeding and energy homeostasis.

**Source of Secretion**
*   Secreted predominantly by the stomach, specifically from the oxyntic gland.

**Target Organs and Mechanism of Action**
*   **Hypothalamus:** Ghrelin acts centrally on the [[arcuate nucleus]] of the hypothalamus, where it specifically activates AGRP-NPY neurons to stimulate food intake.
*   **Anterior Pituitary:** It binds directly to receptors in the anterior pituitary gland to stimulate the secretion of [[growth hormone]].

> [!warning] Diagram Alert
> Flowchart demonstrating Ghrelin secretion from the stomach acting on the arcuate nucleus of the hypothalamus (stimulating AGRP-NPY neurons) and the anterior pituitary to increase food intake and growth hormone release

**Physiological Actions**
*   **Orexigenic Effect:** Acts as a highly potent orexigenic agent, markedly enhancing appetite and increasing food ingestion.
*   **Growth Hormone Secretion:** Directly stimulates the release of growth hormone.
*   **Gastrointestinal Effects:** Increases gastric motility and gastric acid secretion.
*   **Metabolic Effects:** Promotes adipogenesis (fat deposition and storage).

**Regulation of Secretion and Clinical Levels**
The secretion of Ghrelin fluctuates heavily based on the body's nutritional status and exhibits characteristic patterns in various clinical conditions.

| Clinical State / Condition | Ghrelin Levels | Notes |
| :--- | :--- | :--- |
| **Fasting / Pre-prandial** | **Peak (High)** | Levels surge before a meal to trigger hunger. |
| **[[Obesity]]** | **Low** | Paradoxically suppressed in obese individuals. |
| **[[Anorexia Nervosa]]** | **High** | Markedly elevated, acting as a physiological response to severe calorie restriction. |
| **Gastric Bypass Surgery** | **Markedly Reduced** | The surgical reduction of the gastric reservoir diminishes Ghrelin signals, which contributes significantly to the procedure's efficacy in treating severe obesity by reducing appetite. |

> **Mnemonic: GHRELIN**
> Think of a stomach that is **GROWLIN'** (Ghrelin):
> **G**rowth **H**ormone release 
> **R**elease from the stomach 
> **E**nhances appetite 
> **L**evels peak in fasting 
> **I**ncreases motility and acid 
> **N**ervosa (Anorexia) causes it to be high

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
