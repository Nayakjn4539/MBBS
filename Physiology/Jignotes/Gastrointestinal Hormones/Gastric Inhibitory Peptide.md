---
status: pending
tags: []
subject: Physiology
topic: Gastrointestinal Hormones
up: 613
---


# Gastric Inhibitory Peptide (GIP)

## Overview
Gastric Inhibitory Peptide (GIP), also widely known as glucose-dependent insulinotropic peptide, is a vital gastrointestinal hormone belonging to the secretin family of peptides. It functions primarily as an incretin hormone, playing a crucial role in regulating glucose homeostasis and insulin secretion during the digestive phase.

## Synthesis and Secretion
*   **Source:** Secreted primarily by the K cells located in the mucosa of the [[Parts of GI System|duodenum]] and jejunum (upper small intestine).
*   **Stimulus for Secretion:** The release of GIP is triggered by the presence of nutrients in the intestinal lumen. The most potent stimuli include:
    *   Oral [[glucose]] or [[carbohydrates]]
    *   [[Fatty acids]] (lipids)
    *   [[Amino acids]] (hydrolyzed protein)
*   **Pathway:** Once secreted, GIP travels via the endocrine pathway (bloodstream) to reach its target receptors on the beta cells of the pancreas.

> [!warning] Diagram Alert
> Schematic flowchart illustrating the secretion of GIP from intestinal K cells in response to oral glucose, traveling via the bloodstream to bind to GIP receptors on pancreatic beta cells to stimulate insulin release

## Physiological Functions

### 1. The Incretin Effect (Primary Action)
*   GIP is one of the two primary incretins (alongside Glucagon-like peptide-1 or GLP-1).
*   **Mechanism:** GIP binds to specific G-protein-coupled receptors on the pancreatic beta cells.
*   **Action:** It significantly stimulates insulin secretion in a strictly *glucose-dependent* manner (meaning it acts primarily when [[Blood glucose homeostasis|blood glucose levels]] are elevated, such as after a meal). 
*   **Significance:** This explains the **incretin effect**, a physiological phenomenon where an oral glucose load produces a substantially greater insulin spike compared to an intravenous (IV) glucose infusion of the exact same concentration.

### 2. Gastric Inhibition (Secondary Action)
*   **Mechanism:** At supraphysiological or pharmacological doses, GIP exerts inhibitory effects on the stomach.
*   **Action:** It decreases gastric acid secretion and inhibits gastric motility (slowing [[gastric emptying]]). 
*   *Note:* This was the first discovered function of the hormone (hence the name "Gastric Inhibitory Peptide"), but its role as a glucose-dependent insulinotropic peptide is now recognized as its primary physiological function.

### Summary Table: GIP Characteristics

| Feature | Description |
| :--- | :--- |
| **Alternative Name** | Glucose-dependent insulinotropic peptide |
| **Cellular Origin** | K cells |
| **Anatomical Location** | Duodenum and Jejunum |
| **Primary Stimulus** | Oral glucose, fatty acids, amino acids |
| **Primary Target** | [[Beta cells]] of the [[endocrine pancreas]] |
| **Primary Action** | Stimulates insulin secretion |

## Metabolism and Degradation
*   **Enzymatic Breakdown:** GIP has a very short half-life because it is rapidly degraded and inactivated by the enzyme dipeptidyl peptidase-4 (DPP-4). 
*   This rapid clearance ensures that the insulinotropic action is tightly regulated and corresponds strictly to the immediate postprandial (after-meal) period.

## Clinical and Pharmacological Application
*   **[[Type 2 Diabetes Mellitus]] (T2DM):** Because GIP and GLP-1 are degraded by DPP-4, modern pharmacological therapies target this degradation pathway to manage [[Diabetes Mellitus|hyperglycemia]].
*   **DPP-4 Inhibitors (Gliptins):** Drugs such as Sitagliptin and Saxagliptin block the DPP-4 enzyme. By inhibiting this enzyme, the physiological levels of incretins (GIP and GLP-1) are prolonged, which increases insulin release and reduces blood glucose in diabetic patients.

## Mnemonic
To remember the source and action of GIP:
**"GIP makes you say O-K!"**
*   **G**lucose-dependent **I**nsulinotropic **P**eptide
*   Originates from **K** cells.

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
