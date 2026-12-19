---
status: pending
tags: []
subject: Biochemistry
topic: Regulation Of Blood Glucose
up: 342
---
# starvation

### Regulation of Blood Glucose: The Starve-Feed Cycle and Metabolic Adaptations During Starvation

The starve-feed cycle allows the body to maintain caloric homeostasis, ensuring that vital organs receive a continuous supply of metabolic fuels regardless of food intake. The integration of metabolism is primarily governed by the ratio of [[insulin]] to [[glucagon]], alongside counter-regulatory hormones such as [[epinephrine]] and [[cortisol]].

#### Phases of the Starve-Feed Cycle
The cycle is divided into distinct metabolic phases to prioritize glucose delivery to obligatory glucose-consuming tissues (like the brain and [[Red Cells|erythrocytes]]) and mobilize alternative fuels for the rest of the body.

**1. The Well-Fed State (Absorptive State)**
*   **Timeframe:** 0–4 hours postprandial.
*   **Hormonal Profile:** High insulin, low glucagon.
*   **Metabolic Response:** Dietary [[glucose]] is the primary fuel for all tissues. Excess glucose is sequestered via [[glycogenesis]] in the liver and skeletal muscle, and converted to triacylglycerol via [[lipogenesis]] in adipose tissue.

**2. The Early Fasting State (Post-Absorptive State)**
*   **Timeframe:** 4–16 hours after a meal.
*   **Hormonal Profile:** Declining insulin, rising glucagon.
*   **Metabolic Response:** Blood glucose is maintained primarily by hepatic [[glycogenolysis]]. The liver's [[glycogen]] stores (about 70-100g) are sufficient to maintain glucose levels for about 12-18 hours before becoming depleted. 

**3. The Fasting State**
*   **Timeframe:** 16–48 hours.
*   **Hormonal Profile:** Low insulin, high glucagon and epinephrine.
*   **Metabolic Response:** Hepatic [[gluconeogenesis]] becomes the primary source of blood glucose. Precursors include lactate (from erythrocytes and exercising muscle), [[glycerol]] (from adipose [[lipolysis]]), and glucogenic amino acids (predominantly [[alanine]] and [[glutamine]] from muscle proteolysis).

**4. Prolonged Fasting and Starvation**
*   **Timeframe:** >48 hours to several weeks.
*   **Hormonal Profile:** Chronically low insulin, persistently high glucagon, cortisol, and epinephrine.
*   **Metabolic Response:** Unchecked lipolysis floods the liver with [[free fatty acids]]. The liver ramps up [[beta-oxidation]] and diverts excess [[Acetyl-CoA carboxylase|acetyl-CoA]] into [[ketogenesis]], producing [[ketone bodies]] (acetoacetate and beta-hydroxybutyrate). The brain adapts to use ketone bodies, drastically decreasing the need for gluconeogenesis and thus sparing essential muscle protein.

---

#### The Five Phases of Glucose Homeostasis (Cahill's Phases)
George Cahill established five arbitrary phases describing the origin and utilization of blood glucose during prolonged starvation.

| Phase | Origin of Blood Glucose | Tissues Using Glucose | Major Fuel of Brain |
| :--- | :--- | :--- | :--- |
| **I (Well-fed)** | Exogenous (diet) | All tissues | Glucose |
| **II (Early fasting)** | Hepatic glycogenolysis | All (muscle and adipose at diminished rates) | Glucose |
| **III (Fasting)** | Hepatic gluconeogenesis | All (except liver); muscle and adipose use drastically reduced | Glucose |
| **IV (Prolonged fasting)** | Hepatic and renal gluconeogenesis | Brain, erythrocytes, renal medulla | Glucose and Ketone bodies |
| **V (Starvation)** | Renal and hepatic gluconeogenesis (diminished) | Brain (diminished rate), erythrocytes, renal medulla | Ketone bodies and Glucose |

---

#### Organ-Specific Metabolic Adaptations During Starvation

> [!warning] Diagram Alert
> Flowchart illustrating the metabolic interrelationships and substrate exchanges between the liver, adipose tissue, skeletal muscle, and brain during prolonged starvation

**1. Liver**
*   **Glucose Regulation:** Initially provides glucose via glycogenolysis; switches entirely to gluconeogenesis as glycogen depletes.
*   **Lipid Metabolism:** High rates of beta-oxidation provide the [[Adenosine Triphosphate|ATP]] needed to drive gluconeogenesis. Accumulating acetyl-CoA is shunted into ketogenesis.
*   *Key Concept:* The liver synthesizes ketone bodies but cannot utilize them because it lacks the enzyme thiophorase.

**2. Adipose Tissue**
*   Low insulin and high epinephrine activate [[hormone-sensitive lipase]] (HSL).
*   Massive lipolysis degrades triacylglycerol into free fatty acids (fuel for muscle and liver) and glycerol (substrate for hepatic gluconeogenesis).

**3. Skeletal Muscle**
*   **Early Starvation:** Relies on [[fatty acids]] and ketone bodies. Rapid breakdown of muscle protein supplies alanine (via the [[glucose-alanine cycle]]) and glutamine to the liver for gluconeogenesis. 
*   **Prolonged Starvation:** Muscle exclusively oxidizes fatty acids and reduces its reliance on ketone bodies, sparing them for the brain. Proteolysis slows down dramatically to preserve essential structural proteins.

**4. Brain**
*   **Early Starvation:** Completely dependent on glucose.
*   **Prolonged Starvation:** The brain lacks significant glycogen stores and cannot use fatty acids since they do not cross the Blood-Brain Barrier efficiently. As starvation progresses beyond 2-3 weeks, the brain adapts to utilize ketone bodies for up to 70-80% of its energy needs, significantly reducing the whole-body demand for glucose.

**5. Kidneys**
*   In late starvation, the renal cortex upregulates gluconeogenesis, contributing up to 50% of the body's new glucose.
*   To compensate for the [[metabolic acidosis]] caused by high ketone body levels (which are acidic), the kidney takes up glutamine from the blood. Renal glutaminase converts it into alpha-ketoglutarate and [[ammonia]] ($NH_3$). The ammonia buffers the ketoacids and is excreted as ammonium ($NH_4^+$), shifting nitrogen disposal away from urea synthesis.

**6. Erythrocytes (RBCs)**
*   Because red blood cells lack mitochondria, they are utterly incapable of beta-oxidation or utilizing ketone bodies. They remain 100% dependent on glucose via [[anaerobic glycolysis]] throughout all phases of starvation.

---
> **Mnemonic to remember the sequence of fuel depletion/adaptation in starvation:**
> **G**ood **G**uys **F**ight **K**iller **P**athogens!
> * **G**lucose (dietary, used first)
> * **G**lycogen (hepatic glycogenolysis)
> * **F**atty Acids (lipolysis fuels the body)
> * **K**etones (brain adapts to save muscle)
> * **P**rotein (terminal depletion leads to death)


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
