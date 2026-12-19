---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 521
---

# Hypertyrosinemias

### Overview of Hypertyrosinemias

Hypertyrosinemias (also referred to as Tyrosinemias) are a group of inborn errors of metabolism characterized by defects in the catabolic pathway of the amino acid [[Tyrosine]]. Because [[Phenylalanine]] is converted directly into Tyrosine, these disorders also mandate the clinical management of both amino acids. 

> [!warning] Diagram Alert
> Flowchart of the Tyrosine catabolic pathway illustrating the specific enzymatic blocks for Tyrosinemia Type I, Type II, and Type III.

---

### Classification of Hypertyrosinemias

#### 1. Hypertyrosinemia Type I (Hepatorenal Tyrosinemia / Tyrosinosis)
This is the most common and most severe form of [[Tyrosinemia type 1|Tyrosinemia]], primarily affecting the liver and kidneys.

*   **Enzyme Defect:** Fumarylacetoacetate hydrolase.
*   **Pathophysiology:** The block leads to the accumulation of Fumarylacetoacetate and its conversion into highly toxic metabolites, primarily Succinyl acetone and Succinyl acetoacetate. These metabolites cause severe cellular damage and inhibit DNA repair mechanisms.
*   **Clinical Features:**
    *   **Hepatic:** Infants present with an acute hepatic crisis (vomiting, hemorrhage, [[jaundice]], and [[Chronic Liver Disease|hepatomegaly]]) typically between 2 and 6 months of age. Untreated cases progress to [[Primary Biliary Cirrhosis|liver cirrhosis]] and carry a high risk of developing [[hepatocellular carcinoma]].
    *   **Renal:** Progressive renal tubular damage leads to a Fanconi-like syndrome (normal anion gap [[metabolic acidosis]], aminoaciduria, and hyperphosphaturia), which eventually causes Vitamin D resistant rickets.
    *   **Neurological:** Acute [[Inherited Peripheral Neuropathy|peripheral neuropathy]] resembling acute porphyria. This occurs because the accumulating Succinyl acetone severely inhibits the enzyme [[ALA dehydratase]], leading to abnormal [[porphyrin metabolism]].
    *   **Characteristic Odor:** Patients often emit a distinctive **boiled cabbage odor** or rancid butter odor due to elevated methionine metabolites.
*   **Diagnosis:** Elevated Tyrosine and Succinyl acetone in blood and urine.
*   **Treatment:** 
    *   Dietary restriction of Phenylalanine and Tyrosine.
    *   The drug of choice is **Nitisinone (NTBC)**. It works upstream by inhibiting p-Hydroxyphenylpyruvate dioxygenase, preventing the formation of the toxic Succinyl acetone.

#### 2. Hypertyrosinemia Type II (Oculocutaneous Tyrosinemia / Richner-Hanhart Syndrome)
This disorder predominantly affects the eyes, skin, and cognitive development.

*   **Enzyme Defect:** Tyrosine aminotransferase (also known as Tyrosine transaminase).
*   **Pathophysiology:** Inability to perform the first step of Tyrosine catabolism leads to massive accumulation of Tyrosine in the blood and deposition of Tyrosine crystals in tissues.
*   **Clinical Features:**
    *   **Ocular:** Intense photophobia, painful corneal lesions, and corneal ulcers.
    *   **Cutaneous:** Painful, non-pruritic palmoplantar hyperkeratosis (thickened, calloused plaques on the palms and soles).
    *   **Neurological:** Mild to moderate mental retardation and delayed speech development.
*   **Diagnosis:** Greatly elevated plasma Tyrosine levels and excretion of Tyramine in the urine.
*   **Treatment:** Strict adherence to a diet low in Tyrosine and Phenylalanine.

#### 3. Hypertyrosinemia Type III (Neonatal Tyrosinemia)
This is a rare and generally milder variant of the disease. 

*   **Enzyme Defect:** p-Hydroxyphenylpyruvate hydroxylase (also known as p-Hydroxyphenylpyruvate dioxygenase).
*   **Clinical Features:** 
    *   Presents with mild mental retardation and seizures. 
    *   Crucially, there is **no liver damage** and no kidney damage.
    *   In the transient neonatal form, it is often asymptomatic or self-limiting.
*   **Treatment:** Responds well to administration of [[Vitamin C]] (which acts as a cofactor for the enzyme) alongside a transiently protein-restricted diet.

#### 4. Hawkinsinuria (A Variant of Type III)
*   **Enzyme Defect:** An autosomal dominant mutant form of p-Hydroxyphenylpyruvate hydroxylase that exhibits only partial activity.
*   **Clinical Features:** The mutant enzyme creates an abnormal intermediate that reacts with [[Cysteine]] to form the unusual organic acid Hawkinsin. 
*   **Characteristic Odor:** Patients classically present with an unusual **swimming pool odor**.

---

### Quick Review Summary Table

| Type of Tyrosinemia | Defective Enzyme | Primary Affected Organs | Hallmark Clinical Features |
| :--- | :--- | :--- | :--- |
| **Type I (Hepatorenal)** | Fumarylacetoacetate hydrolase | Liver, Kidneys, Nerves | Liver cirrhosis, Fanconi-like syndrome, Hepatocellular carcinoma, Boiled cabbage odor |
| **Type II (Oculocutaneous)** | Tyrosine transaminase | Eyes, Skin, Brain | Corneal ulcers, Palmoplantar hyperkeratosis, Mild mental retardation |
| **Type III (Neonatal)** | p-Hydroxyphenylpyruvate hydroxylase | Brain | Seizures, Mild retardation, **No** liver/kidney damage |
| **Hawkinsinuria** | p-Hydroxyphenylpyruvate hydroxylase (mutant) | Systemic | Excretion of Hawkinsin, Swimming pool odor |

---

### Easy to Remember Mnemonics 

**Mnemonic for Matching Tyrosinemia Types to Enzyme Defects:**
Match the starting letter of the number to the starting letter of the enzyme!
*   **F**irst (Type I) = **F**umarylacetoacetate hydrolase
*   **T**wo (Type II) = **T**yrosine **T**ransaminase
*   t**H**ree (Type III) = p-**H**ydroxyphenylpyruvate **H**ydroxylase

**Mnemonic for the Characteristic Odors in Amino Acidurias:**
*   *Tyrosinemia Type I:* **Cabbage** (Rancid butter/boiled cabbage)
*   *Hawkinsinuria:* **Chlorine/Swimming Pool**
*   *Phenylketonuria (PKU):* **Mousy/Musty**
*   *Maple Syrup Urine Disease:* **Burnt Sugar / Caramel**
*   *Isovaleric Acidemia:* **Sweaty Feet**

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
