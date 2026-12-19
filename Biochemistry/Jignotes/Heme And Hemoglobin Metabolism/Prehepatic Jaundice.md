---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 565
---

# Prehepatic Jaundice

### Prehepatic Jaundice (Hemolytic Jaundice)

Prehepatic Jaundice, also commonly referred to as [[Pre-Hepatic Jaundice|Hemolytic Jaundice]] or Retention Jaundice, occurs when there is an excessive breakdown of red blood cells (hemolysis) leading to an overproduction of [[bilirubin]] that surpasses the liver's maximal capacity to conjugate and excrete it. 

The normal liver has a massive reserve capacity and can conjugate and excrete over 3,000 mg of bilirubin per day (normal daily production is ~300 mg/day). However, in severe hemolytic states, this capacity is overwhelmed, leading to the accumulation of [[Bilirubin Metabolism|unconjugated bilirubin]] (UCB) in the blood.

#### Etiology (Causes of Hemolysis)
The massive destruction of red blood cells can result from defects within the red blood cell itself (intrinsic) or from external factors acting upon the red blood cells (extrinsic).

**Intrinsic Red Blood Cell Defects:**
*   **Hemoglobinopathies:** [[Sickle cell anemia]], [[Thalassemia]].
*   **Enzyme Deficiencies:** [[Glucose-6-phosphate dehydrogenase deficiency]] (G6PD deficiency), [[Abnormalities is Red cell glycolysis|Pyruvate kinase deficiency]].
*   **Membrane Defects:** [[Hereditary spherocytosis]], Hereditary elliptocytosis.

**Extrinsic Factors:**
*   **Immune-Mediated:** Incompatible blood transfusion, [[Auto-immune hemolytic anemia|Autoimmune hemolytic anemia]], [[Hemolytic disease of the newborn]] (Rh incompatibility).
*   **Infections:** [[Malaria]] (destruction of RBCs by the Plasmodium parasite).
*   **Toxins and Venoms:** Certain snake and insect venoms, Carbon tetrachloride toxicity.
*   **Hypersplenism:** Abnormal sequestration and destruction of RBCs in an enlarged spleen.

---

#### Pathophysiology and Biochemical Basis
1.  **Overproduction:** Accelerated RBC lysis vastly increases the degradation of [[heme]] by the macrophage system, forming massive amounts of unconjugated bilirubin.
2.  **Blood Transport:** Unconjugated bilirubin is highly lipid-soluble and is transported bound to [[Albumin|serum albumin]]. Because it is strongly bound to albumin and is water-insoluble, it *cannot* be filtered by the kidneys.
3.  **Hepatic Overload:** The liver takes up and conjugates as much bilirubin as possible, pouring large amounts of [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] into the bile and subsequently into the intestines.
4.  **Intestinal Conversion:** The excess conjugated bilirubin in the gut is reduced by intestinal bacteria into massive amounts of urobilinogen.
5.  **Enterohepatic Circulation & Excretion:** 
    *   A portion of this excess urobilinogen is reabsorbed into the portal blood. The liver cannot re-excrete all of it, causing it to spill over into the systemic circulation and be filtered by the kidneys, resulting in highly increased **urine urobilinogen**.
    *   The unabsorbed urobilinogen remaining in the gut is oxidized to stercobilinogen and stercobilin, giving the feces a very dark brown color.

> [!warning] Diagram Alert
> flowchart showing the pathway of excessive red blood cell breakdown leading to increased unconjugated bilirubin in blood increased urobilinogen in urine and increased stercobilin in feces

---

#### Clinical Manifestations
*   **Acholuric Jaundice:** The patient appears jaundiced (yellowing of skin and sclera), but the urine does *not* contain bilirubin. "Acholuric" literally means "without bile in the urine".
*   **Dark Feces:** The stools are characteristically dark brown due to the heavy load of stercobilin.
*   **Anemia Symptoms:** Pallor, fatigue, and shortness of breath (dyspnea) due to the underlying hemolytic anemia.
*   **Splenomegaly:** Enlargement of the spleen is common due to the increased workload of clearing destroyed RBCs.
*   **Risk of Kernicterus:** In neonates, if the lipid-soluble unconjugated bilirubin exceeds the binding capacity of serum albumin (typically >20-25 mg/dL), it can cross the immature [[Blood-Brain Barrier\|blood-brain barrier]] and deposit in the [[basal ganglia]], causing severe toxic encephalopathy known as Kernicterus.

> **Mnemonic:**
> **H**emolysis **U**nleashes **U**nconjugated bilirubin and **U**robilinogen. (Remember the **3 U**'s of Prehepatic Jaundice: **U**nconjugated hyperbilirubinemia, **U**rine **U**robilinogen increased, and **U**rine bilirubin is completely absent!).

---

#### Laboratory Findings & Diagnosis

The diagnosis of Prehepatic Jaundice relies heavily on differentiating its laboratory profile from hepatic and posthepatic (obstructive) jaundice.

**Blood Profile:**
| Parameter | Finding in Prehepatic Jaundice | Normal Range |
| :--- | :--- | :--- |
| **Total Serum Bilirubin** | Increased (Usually < 5 mg/dL unless severe) | 0.2 - 1.0 mg/dL |
| **Unconjugated (Indirect) Bilirubin** | **Markedly Increased** | 0.2 - 0.7 mg/dL |
| **Conjugated (Direct) Bilirubin** | Normal (or very slightly elevated) | 0.1 - 0.4 mg/dL |
| **[[Alanine Transaminase]] (ALT)** | Normal | 10 - 40 U/L |
| **[[Aspartate Transaminase]] (AST)** | Normal | 10 - 40 U/L |
| **[[Alkaline Phosphatase]] (ALP)** | Normal | 40 - 125 U/L |

**Urine & Feces Profile:**
| Parameter | Finding in Prehepatic Jaundice | Biochemical Reason |
| :--- | :--- | :--- |
| **Urine Bilirubin** | **Absent (Negative)** | UCB is lipid-soluble and albumin-bound; it cannot pass the glomerular filter. |
| **Urine Urobilinogen** | **Markedly Increased (+++)** | High bilirubin load to gut = high urobilinogen formation and subsequent reabsorption. |
| **Fecal Stercobilinogen** | **Markedly Increased** | Massive amounts of pigments reaching the gut turn stools dark brown. |

**Van den Bergh Reaction:**
*   **Result:** **Indirect Positive**.
*   **Basis:** The reagent (diazotized sulfanilic acid) only reacts with the water-soluble conjugated bilirubin directly. Because Prehepatic Jaundice involves water-insoluble unconjugated bilirubin, the reaction only occurs *indirectly* after the addition of alcohol (methanol), which dissolves the UCB and allows it to react.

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
