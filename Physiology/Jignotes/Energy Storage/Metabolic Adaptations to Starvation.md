---
status: pending
tags: []
subject: Physiology
topic: Energy Storage
up: 769
---

# Metabolic Adaptations to Starvation

During the fasting phase or prolonged [[starvation]], the body undergoes highly integrated metabolic shifts. The primary goals are to maintain [[Blood glucose homeostasis|blood glucose]] levels above 60 mg/dL for obligate glucose users (like the [[central nervous system]] and [[Red Cells\|erythrocytes]]) and to mobilize alternative energy substrates for other tissues. 

#### **1. Hormonal Profile of Starvation**
The metabolic response to starvation is driven by a drop in [[insulin]] and a surge in counterregulatory hormones. 
*   **Decreased Insulin:** Promotes catabolic processes, allowing fuel mobilization. 
*   **Increased [[Glucagon]]:** Reaches its peak on the third day of a fast. It stimulates hepatic [[glycogenolysis]] and [[gluconeogenesis]].
*   **Increased [[Catecholamines]] ([[Epinephrine]] and [[Norepinephrine]]):** Stimulate [[lipolysis]] in adipocytes and glycogenolysis in skeletal muscle.
*   **Increased [[Cortisol]] and [[Growth hormone]]:** Play permissive and direct roles in maintaining blood glucose and promoting lipolysis over the long term.

*Mnemonic:* To remember the counterregulatory hormones that oppose insulin, think **"C-G-E-G"** (Glucose's Catabolic Engine Group): **C**ortisol, **G**lucagon, **E**pinephrine, **G**rowth Hormone.

#### **2. Hepatic Adaptations (The Liver)**
The liver acts as the central metabolic hub to synthesize and distribute fuel. Its adaptations occur in three overlapping phases:
*   **Glycogenolysis:** The rapid, short-term catabolism of stored hepatic [[glycogen]] into free [[glucose]]. The liver expresses glucose-6-phosphatase, an enzyme that removes the phosphate group from glucose-6-phosphate, allowing free glucose to exit into the bloodstream.
*   **Gluconeogenesis:** As glycogen stores deplete, the liver synthesizes new glucose from non-carbohydrate precursors. These precursors include lactate (from erythrocytes and exercising muscle), [[glycerol]] (from adipose lipolysis), and gluconeogenic [[amino acids]] (from muscle protein breakdown).
*   **[[Ketogenesis]]:** Driven by high levels of [[free fatty acids]] (FFAs) arriving from adipose tissue. The liver converts FFAs into Acetyl CoA. The massive accumulation of intramitochondrial Acetyl CoA exceeds the capacity of the [[Citric Acid Cycle|TCA cycle]] and is shunted into the synthesis of [[ketone bodies]] (KBs).

> [!warning] Diagram Alert
> Flowchart showing the timeline of hepatic fuel production during starvation, transitioning from glycogenolysis to gluconeogenesis, and finally to ketogenesis

#### **3. Adipose Tissue Adaptations**
*   **Lipolysis:** The low insulin-to-glucagon ratio and elevated catecholamines activate [[hormone-sensitive lipase]].
*   This enzyme breaks down stored [[triglycerides]] into free fatty acids and glycerol.
*   **Fuel Export:** The free fatty acids are exported into the blood (bound to [[albumin]]) to be oxidized by tissues like skeletal muscle and the liver. The glycerol backbone is sent to the liver for gluconeogenesis.

#### **4. Skeletal Muscle Adaptations**
*   **Glucose Sparing:** Low insulin levels cause the internalization of [[Glucose Transporters|GLUT4]] transporters. Without GLUT4 on the cell membrane, skeletal muscle cannot absorb glucose, effectively "sparing" it for the brain and erythrocytes.
*   **Alternative Fuel Utilization:** Myocytes switch to oxidizing free fatty acids and ketone bodies for [[Adenosine Triphosphate|ATP]] production.
*   **Protein Catabolism:** In the early phases of starvation, muscle [[Protein|protein]] is broken down into amino acids (especially [[alanine]] and [[glutamine]]), which are exported to the liver for gluconeogenesis and ketogenesis.

#### **5. Central Nervous System (CNS) Adaptations**
*   Normally, the brain is almost exclusively dependent on glucose for energy.
*   **Late Starvation Switch:** After several days of fasting, as ketone bodies accumulate in the blood, the central nervous system crosses the Blood-Brain Barrier permeability threshold for KBs and begins utilizing them for ATP.
*   *Clinical Significance:* This adaptation is crucial because it significantly reduces the body's need for glucose, which in turn reduces the need for destructive muscle protein degradation necessary to fuel gluconeogenesis. 

#### **Summary of Tissue-Specific Fuel Utilization During Fasting**

| Tissue | Primary Fuel Source (Early Fasting) | Primary Fuel Source (Prolonged Starvation) |
| :--- | :--- | :--- |
| **Brain / Central Nervous System** | Glucose | Ketone bodies |
| **Skeletal Muscle** | Free fatty acids | Free fatty acids |
| **Liver** | Free fatty acids (beta-oxidation) | Free fatty acids (beta-oxidation) |
| **Erythrocytes** | Glucose (anaerobic glycolysis) | Glucose (anaerobic glycolysis) |
| **Adipose Tissue** | Free fatty acids | Free fatty acids |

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
