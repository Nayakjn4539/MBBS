---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 293
---
# Regulation of Glycolysis

The regulation of [[glycolysis]] ensures that [[Adenosine Triphosphate|ATP]] production and the provision of metabolic intermediates meet the immediate demands of the cell. The pathway is tightly regulated at three physiologically irreversible, exergonic steps catalyzed by specific kinases. 

**The 3 Key Regulatory Enzymes:**
1. [[Hexokinase]] / Glucokinase (Step 1)
2. [[Phosphofructokinase|Phosphofructokinase-1]] / PFK-1 (Step 3) — *The committed, rate-limiting step*
3. Pyruvate kinase (Step 10)

*Mnemonic:* **H**ow **P**athways **P**roceed (Hexokinase, Phosphofructokinase-1, Pyruvate kinase).

> [!warning] Diagram Alert
> flowchart showing the glycolytic pathway with the three irreversible regulatory enzyme steps highlighted

---

### 1. Regulation at Hexokinase and Glucokinase
The initial entry of [[glucose]] into the glycolytic pathway is catalyzed by hexokinase in most tissues and by its isoenzyme, glucokinase (Hexokinase IV), in the liver and pancreatic beta-cells.

#### Hexokinase (Most Tissues, e.g., [[Physiological Anatomy of Skeletal Muscle|Skeletal Muscle]], Brain)
* **Allosteric Inhibition:** Strongly inhibited by its own product, glucose-6-phosphate. When glycolysis slows down, glucose-6-phosphate accumulates and shuts down further glucose phosphorylation.
* **Affinity:** Low Km (high affinity), allowing cells to utilize glucose for basic energy needs even when blood levels are extremely low.

#### Glucokinase (Liver, [[Pancreas]])
* **Lack of Product Inhibition:** Not inhibited by glucose-6-phosphate. This allows the liver to continuously trap glucose for [[glycogenesis]] and [[lipogenesis]] after a carbohydrate-rich meal.
* **Affinity:** High Km (low affinity). It functions maximally only when blood glucose is high (postprandial state).
* **Regulation by Glucokinase Regulatory Protein (GKRP):**
  * In the fasting state, fructose-6-phosphate promotes the binding of glucokinase to GKRP, which translocates the enzyme into the [[nucleus]], rendering it inactive.
  * When blood glucose levels rise, glucose competes with fructose-6-phosphate, causing the release of glucokinase into the [[cytosol]] where it becomes catalytically active.
* **Hormonal Induction:** Enzyme transcription is induced by [[insulin]].

| Feature | Hexokinase | Glucokinase |
| :--- | :--- | :--- |
| **Location** | Most tissues | Liver, pancreatic beta-cells |
| **Affinity for Glucose** | High (Low Km) | Low (High Km) |
| **Capacity (Vmax)** | Low | High |
| **Inhibition by G-6-P** | Yes | No |
| **Effect of Insulin** | Not induced | Induced |
| **Function** | Basal cellular glucose metabolism | Clears postprandial blood glucose |

---

### 2. Regulation at Phosphofructokinase-1 
Phosphofructokinase-1 is the most important control point and the rate-limiting step of glycolysis. It catalyzes the conversion of fructose-6-phosphate to fructose-1,6-bisphosphate.

#### Allosteric Regulation
* **Activators:**
  * **Adenosine monophosphate and Adenosine Diphosphate:** Signal a low energy state, strongly activating PFK-1.
  * **[[Fructose-2,6-bisphosphate]]:** The most potent allosteric activator. It completely overrides the inhibitory effect of ATP.
* **Inhibitors:**
  * **ATP:** Signals a high cellular energy state. ATP binds to an allosteric site (distinct from the active site) to decrease the enzyme's affinity for fructose-6-phosphate.
  * **[[Citrate]]:** An intermediate of the [[Citric Acid Cycle|TCA cycle]]. High levels indicate that abundant energy precursors are available, inhibiting PFK-1 to divert glucose towards storage.
  * **Low pH (H+):** Inhibits glycolysis in skeletal muscle during anaerobiosis to prevent life-threatening [[Metabolic Acidosis|lactic acidosis]].

#### The Role of Fructose-2,6-bisphosphate
Fructose-2,6-bisphosphate is not an intermediate of glycolysis, but a powerful regulatory molecule synthesized by a bifunctional enzyme: **Phosphofructokinase-2 / Fructose-2,6-bisphosphatase (PFK-2 / FBPase-2)**.

* **In the Fed State (High Insulin):**
  * Insulin activates protein phosphatase-1, which dephosphorylates the bifunctional enzyme.
  * Dephosphorylation activates the PFK-2 domain and inhibits the FBPase-2 domain.
  * Result: Increased fructose-2,6-bisphosphate $\rightarrow$ Activates PFK-1 $\rightarrow$ **Stimulates Glycolysis**.
* **In the Fasting State (High [[Glucagon]]):**
  * Glucagon increases intracellular [[Adenylyl Cyclase-cAMP System|cAMP]], activating protein kinase A.
  * Protein kinase A phosphorylates the bifunctional enzyme.
  * Phosphorylation inhibits the PFK-2 domain and activates the FBPase-2 domain.
  * Result: Decreased fructose-2,6-bisphosphate $\rightarrow$ Inhibition of PFK-1 $\rightarrow$ **Suppresses Glycolysis** (favoring [[gluconeogenesis]]).

> [!warning] Diagram Alert
> mechanism of bifunctional enzyme PFK-2 and FBPase-2 regulation by insulin and glucagon via phosphorylation and dephosphorylation

---

### 3. Regulation at Pyruvate Kinase
Pyruvate kinase catalyzes the final step of glycolysis, converting phosphoenolpyruvate to [[pyruvate]] and generating ATP via substrate-level phosphorylation.

#### Allosteric Regulation
* **Activator:**
  * **Fructose-1,6-bisphosphate:** Acts via **feed-forward activation**. This ensures that once PFK-1 commits a molecule to the pathway, the intermediates do not bottleneck and are rapidly pushed through to the end.
* **Inhibitors:**
  * **ATP:** Signals high energy status.
  * **[[Alanine]]:** Synthesized directly from pyruvate; its accumulation signals that abundant building blocks are present.
  * **Acetyl-CoA and Long-chain [[fatty acids]]:** Indicate that alternative lipid energy sources are actively being oxidized.

#### Covalent Modification (Liver Isozyme Only)
* **Phosphorylation (Fasting state):** Elevated glucagon activates protein kinase A, which phosphorylates and **inactivates** hepatic pyruvate kinase. This prevents the liver from consuming glucose while simultaneously trying to synthesize it via gluconeogenesis.
* **Dephosphorylation (Fed state):** Elevated insulin promotes dephosphorylation, restoring pyruvate kinase activity to facilitate forward glycolysis.
* *Note: The muscle isozyme of pyruvate kinase lacks this specific phosphorylation site. This allows muscle glycolysis to continue functioning during a "fight or flight" response despite high circulating levels of [[epinephrine]].*

---

### Summary of Hormonal Control of Glycolysis
Hormonal control primarily dictates metabolism in the liver to regulate whole-body blood glucose homeostasis.

| Hormone | Metabolic State | Action on Glycolytic Enzymes | Net Effect on Glycolysis |
| :--- | :--- | :--- | :--- |
| **Insulin** | Well-fed state | **Induces** transcription of Glucokinase, PFK-1, and Pyruvate kinase.<br>**Dephosphorylates** regulatory enzymes (activates them). | **Stimulates** |
| **Glucagon** (and Epinephrine) | Fasting / Starvation / Stress | **Represses** synthesis of key glycolytic enzymes.<br>**Phosphorylates** regulatory enzymes (inactivates them). | **Inhibits** |

*Mnemonic for Hormonal Regulation:*
* **I**nsulin = **I**nduces glycolysis, puts phosphates **I**n the bin (dephosphorylates).
* **G**lucagon = **G**oes for Gluconeogenesis, **G**ives phosphates (phosphorylates).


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
