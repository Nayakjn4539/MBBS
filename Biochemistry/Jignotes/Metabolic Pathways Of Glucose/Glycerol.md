---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 311
---

# Glycerol

### Overview of Glycerol Metabolism
Glycerol serves as a critical metabolic bridge between [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]] and [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]]. It forms the structural backbone of [[triacylglycerols]] (neutral fats) and [[phospholipids]]. Depending on the body's nutritional state, glycerol can either be derived from [[glucose]] to store energy (lipogenesis) or be utilized as a substrate to synthesize glucose (gluconeogenesis).

### Sources and Transport of Glycerol
*   **Fasting State (Lipolysis):** During fasting or starvation, triacylglycerols stored in adipose tissue are hydrolyzed by enzymes, predominantly [[hormone-sensitive lipase]], into free fatty acids and glycerol. 
*   **Tissue Specificity and Transport:** Adipose tissue lacks the essential enzyme glycerokinase (also known as glycerol kinase), meaning it cannot utilize or recycle the glycerol it produces. Consequently, the free glycerol is released into the bloodstream and delivered to organs that possess this enzyme, primarily the liver and kidneys.

> [!warning] Diagram Alert
> Flowchart illustrating the breakdown of triacylglycerols in adipose tissue, the release of glycerol into the bloodstream, and its subsequent uptake by the liver for gluconeogenesis

### Pathway: Glycerol to Glucose (Gluconeogenesis)
In the liver and kidneys, glycerol acts as a major non-carbohydrate precursor for [[gluconeogenesis]]. The conversion of glycerol into glucose follows a specific enzymatic sequence:
1.  **Phosphorylation:** Free glycerol is activated by the enzyme glycerokinase using one molecule of ATP to form glycerol-3-phosphate (also called alpha-glycero-P).
2.  **Oxidation:** Glycerol-3-phosphate undergoes oxidation catalyzed by glycerol-3-phosphate dehydrogenase, which requires NAD+ as a coenzyme. This reaction produces dihydroxyacetone phosphate (DHAP) and NADH + H+.
3.  **Integration into Gluconeogenesis:** DHAP can be reversibly converted to glyceraldehyde-3-phosphate by the enzyme triose phosphate isomerase. These triose phosphates then proceed upward through the reversed reactions of [[glycolysis]] to ultimately form glucose.

*Mnemonic:* **L**iver **K**eeps **G**lycerol – Reminds you that the **L**iver and **K**idneys have **G**lycerokinase, while adipose tissue does not.

### Pathway: Glucose to Glycerol (Lipogenesis)
During the well-fed state, the body stores excess glucose as fat. Because adipose tissue cannot directly phosphorylate free glycerol, it must rely entirely on glycolysis to provide the glycerol backbone for triacylglycerol synthesis.
*   Intracellular glucose undergoes glycolysis to yield the intermediate dihydroxyacetone phosphate (DHAP).
*   DHAP is then reduced by the NADH-dependent enzyme glycerol-3-phosphate dehydrogenase to form glycerol-3-phosphate.
*   This newly formed glycerol-3-phosphate is subsequently esterified with free fatty acids to synthesize and store triacylglycerols.

### Tissue Comparison: Handling of Glycerol
The metabolic fate of glycerol strictly depends on the tissue's enzymatic profile.

| Feature | Liver & Kidneys | Adipose Tissue & [[Physiological Anatomy of Skeletal Muscle\|Skeletal Muscle]] |
| :--- | :--- | :--- |
| **Presence of Glycerokinase** | Present | Absent |
| **Ability to utilize free Glycerol** | Yes, converts it to glycerol-3-phosphate | No, must release it into the blood |
| **Source of Glycerol-3-phosphate** | Phosphorylation of free glycerol OR reduction of DHAP | Strictly from the reduction of DHAP via glycolysis |
| **Primary metabolic role** | Gluconeogenesis (glucose production) | [[Lipogenesis]] (fat storage) |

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
---
