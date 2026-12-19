---
status: pending
tags: []
subject: Physiology
topic: Principles Of Digestion And Absorption
up: 704
Date: 2026-09-18
Time: 19:14
video link:
---

# Absorption of Vitamin B12

### Overview of [[Vitamin B12]] Absorption

Vitamin B12 (also known as cobalamin or the extrinsic factor of Castle) is a crucial nutrient required for red blood cell maturation and neurological health. It is primarily found in animal food sources (liver, meat), making strict vegetarians (vegans) susceptible to dietary deficiency. Because it is a large and complex molecule, its absorption requires a highly specialized, multi-step process involving gastric, pancreatic, and intestinal secretions.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step journey of Vitamin B12 from ingestion to systemic circulation, showing the roles of R-binder, Intrinsic Factor, Pancreatic enzymes, and the Terminal Ileum

---

### Step-by-Step Mechanism of Absorption

#### 1. Gastric Phase
*   Upon reaching the stomach, Vitamin B12 encounters gastric R binder protein (also known as cobalophilin). 
*   Simultaneously, the [[parietal cells]] (or oxyntic cells) located in the body and fundus of the stomach secrete Intrinsic factor (IF), a vital glycoprotein.
*   At this stage, Vitamin B12 binds to the gastric R binder protein to form a complex that protects the vitamin from early degradation by harsh gastric acids.

#### 2. Duodenal Phase (Role of the Pancreas)
*   As the chyme moves into the small intestine, pancreatic secretions play a vital role. 
*   Pancreatic proteolytic activity, primarily driven by the enzyme [[trypsin]], cleaves the gastric R binder protein away from Vitamin B12.
*   Once freed from the R-binder, Vitamin B12 binds exclusively with Intrinsic factor to form the IF-B12 complex. 
*   In this bound state, the vitamin is highly protected from digestion by local gastrointestinal secretions.

#### 3. Ileal Phase (Receptor-Mediated Uptake)
*   The IF-B12 complex travels safely through the jejunum and arrives at the terminal ileum.
*   The brush border membranes of the mucosal cells in the terminal ileum possess specific receptor sites called cubilin, a specialized lipoprotein.
*   The IF-B12 complex binds to cubilin and is absorbed into the enterocyte via [[endocytosis]] (specifically pinocytosis), taking both the vitamin and the intrinsic factor through the cell membrane.

#### 4. Intracellular Transport and Systemic Circulation
*   Inside the [[Simple diffusion|epithelial cells]], Vitamin B12 dissociates from Intrinsic factor.
*   It then enters the mitochondria of the cell, where it binds with a transport protein known as Transcobalamin II (TC II).
*   The newly formed TC II-B12 complex enters the portal blood and is rapidly cleared by the liver through receptor-mediated endocytosis to be stored or utilized by the body.

---

### Intrinsic Factor-Independent Absorption

While the IF-dependent pathway is the primary route, a secondary mechanism exists:
*   Approximately 2% of dietary Vitamin B12 can be absorbed independently of Intrinsic factor.
*   This alternative absorption process does not exhibit saturation and occurs *faster* than the IF-dependent route.
*   **Clinical Application:** Because of this pathway, high doses of orally administered Vitamin B12 (e.g., 1 mg/day) can be successfully used as an adjunct to intramuscular or intravenous therapy for treating [[pernicious anemia]].

---

### Applied Physiology & Clinical Significance

Disruptions at any stage of the absorption pathway lead to malabsorption and subsequent [[Vitamin B12 deficiency]], often manifesting as [[megaloblastic anemia]] and neurological defects.

| Pathology / Condition | Pathophysiological Mechanism |
| :--- | :--- |
| **Pernicious Anemia** | An autoimmune disease destroying parietal cells or causing gastric atrophy, leading to absent Intrinsic factor production. Without IF, B12 cannot be absorbed. |
| **[[Gastrectomy]]** | Surgical removal of the stomach removes the source of Intrinsic factor, inevitably causing megaloblastic anemia if B12 is not supplemented. |
| **[[Chronic Pancreatitis]]** | Reduced trypsin and pancreatic proteolytic activity prevents the cleavage of gastric R binder protein. Consequently, B12 cannot bind to IF, leading to impaired absorption. |
| **Congenital Vitamin B12 Deficiency** | Occurs despite normal gastric function and normal IF secretion. It is caused by a congenital lack of functional cubilin (ileal receptors) that recognize the IF-B12 complex. |
| **Terminal Ileum Resection** | Surgical removal or diseases affecting the terminal ileum (e.g., severe Crohn's disease) permanently remove the sole absorption site of the IF-B12 complex. |

*Note on Diagnostic Testing:* The **[[Schilling test]]** is a classic clinical tool used to evaluate suspected pernicious anemia and pinpoint the exact defect in B12 absorption (e.g., differentiating between gastric intrinsic factor deficiency versus pancreatic insufficiency). 

---

### ðŸ§  Mnemonic for Vitamin B12 Absorption

To remember the sequence of B12 absorption, just remember that B12 needs a **GRIP** on the gut!
*   **G**astric **R**-binder (B12's first partner in the stomach)
*   **R**emoved by Pancreas (Trypsin removes the R-binder in the duodenum)
*   **I**ntrinsic Factor (Binds B12 next, originating from the stomach)
*   **P**inocytosis in the Terminal Ileum (Cubilin receptor takes them both in)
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
