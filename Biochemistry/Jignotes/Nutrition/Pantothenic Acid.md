---
status: pending
tags: []
  [
    Pantothenic_Acid,
    Vitamin_B5,
    Coenzyme_A,
    Acyl_Carrier_Protein,
    Burning_Foot_Syndrome,
    Pantothenate_Kinase_Associated_Neurodegeneration,
    Nutrition,
    Metabolism,
  ]
subject: Biochemistry
topic: Nutrition
up: 673
---

# Pantothenic Acid

### **Pantothenic Acid ([[Vitamin B5]])**

**Synonyms:** Filtrate factor, `Chick antidermatitis factor, `Antigray hair factor.

#### **Chemistry and Structure**

- **Composition:** `Pantothenic acid` is a water-soluble B-complex vitamin consisting of **Î²-alanine** in a peptide (amide) linkage with a dihydroxy dimethyl butyric acid, known as **pantoic acid**.
- **Active Coenzyme Forms:** It does not function independently but acts as a structural component of two crucial metabolic molecules:
  1.  **Coenzyme A (CoA)**: Serves as an acyl group carrier in over 70 enzymatic reactions.
  2.  **Acyl Carrier Protein (ACP)**: A crucial domain of the [[Fatty Acid Synthase complex]].

> [!warning] Diagram Alert
> Chemical structure of Pantothenic acid showing the linkage between pantoic acid and beta-alanine, and its conversion to Coenzyme A

#### **Dietary Sources and Daily Requirements**

The name is derived from the Greek word _pantos_, meaning "everywhere," reflecting its widespread distribution in nature.

- **Synthesis:** It is endogenously synthesized by `intestinal normal flora (bacteria), which meets a fair amount of the daily requirement.
- **Rich Sources:** Royal jelly (richest known source), `liver, [[kidney]], `egg yolk, [[yeast]], `meat, and `legumes.
- **Poor Sources:** Fruits, vegetables, and milk.
- **Recommended Daily Allowance (RDA):** The exact human requirement is not clearly established due to its ubiquitous presence and gut synthesis. An estimated safe intake is **5 to 10 mg/day** for an adult. Requirements increase during `pregnancy, [[Physiology of Lactation|lactation]], severe stress, and prolonged `antibiotic therapy (which destroys gut flora).

---

#### **Biochemical and Metabolic Functions**

`Pantothenic acid` operates exclusively via its incorporation into `Coenzyme A` and `Acyl Carrier Protein`. Its central role revolves around the transfer of acyl groups (activated thiol esters).

**Key Metabolic Pathways Involving Vitamin B5:**

| Metabolic Role                                                                               | Biochemical Mechanism                                                                                                                                                                                                                                            |
| :------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism\|Carbohydrate Metabolism]]** | Participates in the `tricarboxylic acid cycle ([[Citric Acid Cycle\|Krebs cycle]]) via the formation of `Acetyl CoA and `Succinyl CoA. Essential for the oxidative decarboxylation of pyruvate to acetyl-CoA.                                                    |
| **[[Lipids\|Lipid Metabolism]]**                                                             | Crucial for **Î²-oxidation of fatty acids** (formation of Fatty Acyl CoA) and **[[Lipogenesis\|fatty acid synthesis]]** (acts through the phosphopantetheine moiety of ACP). Also vital for [[cholesterol synthesis]] (via HMG CoA) and [[ketogenesis]]. |
| **Endocrine Function**                                                                       | Required for the synthesis of `adrenocortical hormones ([[steroid hormones]]) from active acetate and cholesterol.                                                                                                                                               |
| **Heme Biosynthesis**                                                                        | `Succinyl CoA` condenses with [[glycine]] to form `delta-aminolevulinic acid (ALA), the first step in `porphyrin and [[heme]] synthesis.                                                                                                                         |
| **Detoxification**                                                                           | Involved in acetylation reactions during Phase II xenobiotic metabolism (e.g., detoxification of drugs like sulfonamides).                                                                                                                                       |

---

#### **Deficiency Manifestations**

Because of its widespread distribution in food and synthesis by `intestinal bacteria, a pure dietary deficiency of `Pantothenic acid` is extremely rare in humans.

**1. Gopalan's Burning Foot Syndrome (Nutritional Melalgia)**

- Observed historically in prisoners of war, famine victims, and chronic alcoholics.
- **Clinical Features:**
  - Severe `paresthesia (burning, lightning-like pain and numbness) in the lower extremities (toes and soles).
  - `Staggering gait due to impaired neuromuscular coordination.
  - Fatigue, `muscle weakness, and severe `sleep disturbances.

**2. Experimental Deficiency (Human & Animal)**

- In humans (induced by feeding antagonists like Pantoyltaurine or `Ï‰-methyl Pantothenate), it leads to gastrointestinal disturbances, depression, and `myelin degeneration of peripheral nerves.
- In experimental animals, deficiency causes [[fatty liver]], `adrenal necrosis, reduced [[steroidogenesis]], and anemia (due to reduced [[heme synthesis]]).

---

#### **Associated Genetic Disorders**

**Pantothenate Kinase-Associated Neurodegeneration (PKAN)**
_(Formerly known as Hallervorden-Spatz Syndrome)_

- A rare autosomal recessive `neurodegenerative disorder caused by mutations in the *PANK2* gene (which encodes `pantothenate kinase, the first enzyme in CoA synthesis).
- **Clinical Features:** [[Chorea]], [[dystonia]], parkinsonian features, and `mental retardation.
- **Radiological Hallmark:** MRI shows an **"eye of the tiger sign"** (a hyperintense central area surrounded by a hypointense rim in the [[globus pallidus]] and [[substantia nigra]] due to massive iron accumulation).

---

#### **Mnemonic for Vitamin B5 Functions**

Remember the **"5 A's"** of Vitamin B**5**:

1. **A**cyl Carrier Protein (ACP) component
2. **A**cetyl CoA component
3. **A**drenocortical hormone synthesis
4. **A**cetylation reactions (detoxification)
5. **A**nemia (prevented by its role in heme synthesis via Succinyl CoA)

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
