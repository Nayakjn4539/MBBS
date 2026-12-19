---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 209
---
# Cardiolipin

### Cardiolipin (Diphosphatidylglycerol)

#### Chemistry and Structure
*   **Definition:** Cardiolipin is a complex glycerophospholipid originally isolated from heart muscle (myocardium). 
*   **Chemical Name:** Diphosphatidylglycerol.
*   **Structural Composition:** It is composed of two molecules of phosphatidic acid covalently linked together by a central molecule of [[glycerol]] through their phosphate groups.
*   **Synthesis:** It is synthesized when CDP-diacylglycerol combines with glycerol 3-phosphate to form phosphatidylglycerol. This intermediate then combines with another molecule of phosphatidylglycerol to finally produce cardiolipin.

> [!warning] Diagram Alert
> Molecular structure of cardiolipin demonstrating two phosphatidic acid molecules linked by a central glycerol backbone

#### Location and Biological Functions
*   **Subcellular Location:** It is the major lipid component of the [[ATP Synthase|inner mitochondrial membrane]].
*   **Metabolic Role:** Cardiolipin is strictly required for the maintenance of mitochondrial structure and the optimal functioning of the [[electron transport chain]] (ETC) for energy production.

#### Clinical Significance & Non-Autoimmune Disorders
Decreased levels or altered metabolism of cardiolipin result in mitochondrial dysfunction, which is implicated in several clinical states:

| Disease / Condition | Clinical Feature |
| :--- | :--- |
| **Barth syndrome** | A rare genetic cardioskeletal myopathy caused by defective cardiolipin remodeling. |
| **[[Heart failure]]** | Impaired myocardial energy production secondary to mitochondrial defects. |
| **[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]** | Associated with decreased mitochondrial efficiency. |
| **Aging** | Progressive decline in mitochondrial function linked to cardiolipin alterations. |

#### Immunological Properties and Disease Associations
Cardiolipin holds a unique clinical position because it is the **only** human phospholipid that possesses strong antigenic properties. 

**1. Cross-Reactivity in [[Syphilis]]**
*   Cardiolipin is highly recognized by antibodies raised against [[Treponema pallidum]] (the spirochete responsible for syphilis).
*   This specific antigen-antibody interaction is the biochemical basis for non-treponemal serological tests used to screen for syphilis.

**2. [[Antiphospholipid Antibody Syndrome]] (APS)**
*   **Pathogenesis:** In certain [[autoimmune diseases]], the body produces autoantibodies specifically directed against membrane phospholipids, particularly targeting cardiolipin.
*   **Thrombotic Risk:** The presence of these autoantibodies creates a hypercoagulable state, putting the patient at high risk for dangerous thrombotic episodes (intravascular blood clots).
*   **Obstetric Complications:** APS is a major contributor to poor pregnancy outcomes. The presence of antiphospholipid antibodies against cardiolipin during pregnancy can cause:
    *   Miscarriage (spontaneous abortion)
    *   [[Eclampsia]] 
    *   [[Preterm labor]]

---

**Mnemonic to remember APS Pregnancy Complications:**
Think of the acronym **MEP** (Mothers Experience Problems):
*   **M** – Miscarriage
*   **E** – Eclampsia
*   **P** – Preterm labor

**Mnemonic for Cardiolipin Structure & Function:**
**"Cardio-Lipin is Double-PA-G in the IMM"**
*   **Double-PA-G**: **2 P**hosphatidic **A**cids + 1 **G**lycerol
*   **IMM**: **I**nner **M**itochondrial **M**embrane 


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
