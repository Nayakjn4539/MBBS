---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 733
---

# Lipolysis

### Definition and Overview

Lipolysis is the catabolic process in which [[triglycerides]] (neutral fats) are hydrolyzed into [[free fatty acids]] (FFAs) and [[glycerol]]. In the context of [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]] and transport, lipolysis occurs in three distinct physiological compartments, each mediated by specific enzymes.

> [!warning] Diagram Alert
> Flowchart showing the three compartments of lipolysis: intestinal lumen, intravascular space, and intracellular space, with their respective primary enzymes

### The Three Compartments of Lipolysis

| Type of Lipolysis | Location | Primary Enzyme | Function |
| :--- | :--- | :--- | :--- |
| **Gastrointestinal** | [[Parts of GI System\|Small intestine]] (Lumen) | Pancreatic lipase | Hydrolyzes dietary triglycerides into FFAs and 2-monoglycerides for absorption into [[Absorption of Carbohydrates\|enterocytes]]. Requires colipase and [[bile salts]]. |
| **Intravascular** | Capillary endothelium (Muscle, Heart, Adipose) | [[Lipoprotein lipase]] (LPL) | Extracts FFAs from circulating [[chylomicrons]] and Very low-density lipoprotein (VLDL) for tissue utilization or storage. |
| **Intracellular** | Adipocytes (Cytosol) | [[Hormone-sensitive lipase]] (HSL) | Mobilizes stored body fat during fasting, stress, or exercise to supply energy to peripheral tissues. |

---

### Mechanism of Intracellular Lipolysis (Fat Mobilization)

Stored triglycerides in adipose tissue are broken down in a sequential, three-step enzymatic cascade during the interdigestive (fasting) phase or during physiological stress.

1. **Step 1 (Initiation):**
   * Enzyme: Adipose triglyceride lipase (ATGL)
   * Action: Cleaves the first fatty acid from the triglyceride, forming a diglyceride (diacylglycerol).
2. **Step 2 (Rate-Limiting):**
   * Enzyme: Hormone-sensitive lipase (HSL)
   * Action: Cleaves the second fatty acid from the diglyceride, forming a monoglyceride (monoacylglycerol).
3. **Step 3 (Completion):**
   * Enzyme: Monoglyceride lipase (MGL)
   * Action: Cleaves the final fatty acid, releasing free glycerol.

---

### Hormonal Regulation of Intracellular Lipolysis

The regulation of Hormone-sensitive lipase (HSL) is strictly governed by the body's energy needs, functioning via phosphorylation/dephosphorylation cascades. 

#### 1. Stimulators of Lipolysis (Catabolic Hormones)
These hormones activate lipolysis during fasting, stress, or "fight-or-flight" responses:
* **[[Epinephrine]] and [[Norepinephrine]]:** Bind to $\beta_1$ and $\beta_2$ [[adrenergic receptors]].
* **[[Glucagon]]:** Binds to its specific G-protein coupled receptor on adipocytes.
* **Mechanism:** Receptor activation stimulates [[Adenylyl Cyclase-cAMP System|Adenylate cyclase]] $\rightarrow$ increased intracellular [[cyclic AMP]] (cAMP) $\rightarrow$ activation of Protein kinase A (PKA) $\rightarrow$ phosphorylation and activation of HSL.
* **Permissive Hormones:** [[Cortisol]], [[Thyroid hormones]], and [[Growth hormone]] upregulate receptor expression and amplify the lipolytic response to catecholamines.

> **Mnemonic for Lipolysis Stimulators:**
> **"GET C**atabolic **F**ast!**"**
> **G**lucagon
> **E**pinephrine
> **T**hyroid hormones
> **C**ortisol
> **F**asting

#### 2. Inhibitors of Lipolysis (Anabolic Hormones)
* **[[Insulin]]:** The primary anti-lipolytic hormone. 
* **Mechanism:** Binds to the Tyrosine kinase receptor $\rightarrow$ activates Phosphodiesterase $\rightarrow$ degrades cAMP to 5'-AMP $\rightarrow$ inactivates Protein kinase A $\rightarrow$ dephosphorylates (inactivates) HSL. 

> [!warning] Diagram Alert
> Cell signaling pathway in an adipocyte comparing the stimulatory cAMP-PKA cascade of glucagon/epinephrine versus the inhibitory phosphodiesterase cascade of insulin on Hormone-sensitive lipase

---

### Transport and Fate of Lipolysis Products

Once lipolysis occurs within the adipocytes, the end products must be transported to target tissues for utilization.

#### Transport of Free Fatty Acids (FFAs)
* **Mechanism:** Because FFAs are highly hydrophobic, they rapidly diffuse across the adipocyte membrane and bind non-covalently to [[Albumin|Serum albumin]] in the blood. 
* **Target Tissues:** Transported to skeletal muscle, cardiac muscle, and the liver.
* **Utilization:** 
  * Muscle/Heart: Undergo [[Beta-oxidation]] in the [[mitochondria]] to generate ATP.
  * Liver: Used for energy or converted into [[Ketone bodies]] ([[Ketogenesis]]) during prolonged starvation.
  * *Note:* The brain and erythrocytes cannot utilize FFAs for energy.

#### Transport of Glycerol
* **Mechanism:** Glycerol is water-soluble and travels freely dissolved in the plasma.
* **Target Tissue:** Liver (adipocytes lack glycerol kinase and cannot reuse glycerol).
* **Utilization:** Phosphorylated by Glycerol kinase into Glycerol-3-phosphate. It can then be channeled into:
  1. [[Gluconeogenesis]] (to maintain blood glucose levels).
  2. [[Glycolysis]] (to generate ATP).

---

### Clinical and Pathophysiological Significance

#### 1. Diabetic Ketoacidosis (DKA)
* Seen primarily in uncontrolled [[Type 1 Diabetes Mellitus]].
* **Pathophysiology:** The absolute absence of Insulin removes the primary inhibitory brake on Hormone-sensitive lipase. Concurrently, elevated Glucagon and Epinephrine strongly stimulate lipolysis.
* **Result:** Massive release of FFAs into the circulation $\rightarrow$ liver converts excess FFAs into huge amounts of Ketone bodies $\rightarrow$ overwhelms buffering capacity $\rightarrow$ [[Metabolic acidosis]] and Ketonemia.

#### 2. Familial Chylomicronemia Syndrome (Type I Hyperlipoproteinemia)
* **Pathophysiology:** Genetic deficiency of Lipoprotein lipase (LPL) or its necessary cofactor, [[Apolipoproteins|Apolipoprotein C-II]].
* **Result:** Inability to perform intravascular lipolysis of dietary fats $\rightarrow$ massive accumulation of chylomicrons in the blood $\rightarrow$ severe [[Hypertriglyceridemia]], eruptive xanthomas, and recurrent [[Acute pancreatitis]].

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
