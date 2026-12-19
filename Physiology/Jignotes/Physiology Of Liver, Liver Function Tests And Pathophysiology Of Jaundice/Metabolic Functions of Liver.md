---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Liver, Liver Function Tests And Pathophysiology Of Jaundice
up: 645
---

# Metabolic Functions of Liver

The liver is a massive, chemically reactant pool of cells that acts as the metabolic powerhouse of the human body. It receives a high blood flow via the portal vein and hepatic artery, ensuring an immense supply of nutrients and oxygen to the [[Bilirubin Metabolism|hepatocytes]]. The liver shares substrates and energy across different metabolic systems and synthesizes numerous substances essential for whole-body homeostasis. 

> [!warning] Diagram Alert
> Major metabolic pathways of Carbohydrates, Lipids, and Proteins in the Hepatocyte

#### 1. [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|Carbohydrate Metabolism]]
The liver plays a central role in maintaining normal [[Blood glucose homeostasis|blood glucose concentration]], performing what is known as the **glucose buffer function**. 
*   **[[Glycogenesis]] and Storage:** Removes excess glucose from the blood post-prandially and stores it as [[glycogen]]. 
*   **[[Glycogenolysis]]:** Breaks down stored glycogen to return glucose to the blood when systemic levels fall. 
*   **Sugar Conversion:** Converts dietary sugars like [[galactose]] and [[fructose]] into [[glucose]].
*   **[[Gluconeogenesis]]:** Synthesizes glucose from non-carbohydrate precursors (like amino acids and glycerol) during the fasting phase to maintain normal blood glucose levels.

#### 2. [[Metabolic Changes During Lactation#Protein Metabolism|Protein Metabolism]]
Hepatic protein metabolism is critical for survival; without it, death can occur rapidly.
*   **Deamination:** Removes amino groups from [[amino acids]], a necessary step before they can be used for energy or converted into carbohydrates/fats.
*   **Ammonia Detoxification & [[Urea Cycle]]:** The liver is the *only* organ that expresses the complete Krebs-Henseleit cycle (urea cycle). It converts highly toxic [[ammonia]] (generated from protein catabolism and bacterial action in the gut) into non-toxic urea for renal excretion. Accumulation of ammonia leads to hepatic encephalopathy.
*   **Synthesis of [[Plasma Proteins]]:** Synthesizes almost all plasma proteins (except [[immunoglobulins]]), including [[albumin]] (which determines plasma oncotic pressure), [[clotting factors]] (e.g., fibrinogen, prothrombin), and acute-phase proteins. 
*   **Synthesis of Nonessential Amino Acids:** Transfers amino radicals to keto acids (via transamination) to form required nonessential amino acids.

> [!warning] Diagram Alert
> Overview of the Urea Cycle and Ammonia metabolism in the liver

#### 3. [[Lipids|Lipid Metabolism]]
While fat metabolism occurs in many cells, it occurs extremely rapidly and efficiently in the liver.
*   **Beta-Oxidation:** Splits [[fatty acids]] into two-carbon [[Acetyl-CoA carboxylase|acetyl-CoA]] radicals. The liver uses some for its own energy but converts the excess into acetoacetic acid ([[ketone bodies]]), which is transported to other tissues for energy.
*   **Lipid Synthesis:** Synthesizes large quantities of [[cholesterol]], [[phospholipids]], and various [[lipoproteins]] (like VLDL, LDL, HDL) used for packaging and transporting lipids.
*   **[[Lipogenesis]]:** Synthesizes fat from excess proteins and carbohydrates for storage in adipose tissue.
*   **Cholesterol Excretion:** Converts excess cholesterol into [[bile acids]] for excretion.

#### 4. Storage Functions (Vitamins and Minerals)
The liver acts as a significant storage site for essential nutrients.
*   **Vitamin Storage:** Stores massive quantities of **[[Vitamin A]]** (sufficient for up to 10 months), **[[Vitamin D]]**, and **[[Vitamin B12]]** (sufficient for 1-plus years).
*   **Iron Storage:** Operates the **apoferritin-[[Iron Storage|ferritin]] system**. The liver stores more iron than any other tissue (except for iron within red blood cell hemoglobin). When iron is abundant, it binds to apoferritin to form ferritin, acting as a highly capable blood iron buffer. 

#### 5. Detoxification and Excretion
The liver functions as the ultimate "garbage disposal" for xenobiotics and metabolic waste.
*   **Detoxification:** Utilizes hepatic [[cytochrome P450]] enzymes to modify both endogenous and exogenous toxins (like drugs and alcohol). This includes **Phase I reactions** (oxidation, hydroxylation) and **Phase II reactions** (conjugation with glucuronic acid, sulfate, or glutathione) to make them water-soluble for excretion.
*   **Excretion into Bile:** Secretes [[bilirubin]] (the end product of hemoglobin breakdown) and lipid-soluble waste products into [[bile]] for elimination via feces.

#### 6. Endocrine and Hormone Metabolism
The liver acts as a modulator and degradation site for the endocrine system.
*   **Hormone Degradation:** Catabolizes and inactivates hormones such as [[insulin]], [[glucagon]], and [[cortisol]].
*   **Hormone Activation/Synthesis:**
    *   Converts [[thyroxine]] (T4) into its more active form, [[triiodothyronine]] (T3).
    *   Hydroxylates Vitamin D3 to form 25-hydroxycholecalciferol.
    *   Secretes Somatomedin (insulin-like growth factor), mediating the effects of [[growth hormone]].

---

### Summary Table of Hepatic Metabolic Functions

| Category | Key Hepatic Functions | Clinical/Physiological Significance |
| :--- | :--- | :--- |
| **Carbohydrates** | Glycogenesis, Glycogenolysis, Gluconeogenesis | Maintains constant blood glucose concentration (Glucose buffer function). |
| **Proteins** | Urea Cycle, Deamination, Synthesis of Albumin & Clotting Factors | Prevents hepatic encephalopathy; maintains oncotic pressure & hemostasis. |
| **Lipids** | Beta-oxidation, Ketogenesis, Synthesis of Cholesterol & Lipoproteins | Provides alternate energy substrates (ketones) to the brain/tissues during fasting. |
| **Vitamins & Minerals**| Storage of Vitamin A, D, B12, and Iron (Ferritin) | Acts as a long-term nutritional reservoir and blood iron buffer. |
| **Detoxification** | Cytochrome P450 oxidation, Conjugation | Prevents systemic accumulation of drugs, toxins, and bilirubin. |

***

**Mnemonic to remember the core Metabolic Functions of the Liver:**
**"C-P-R F-O-R E-V-E-R"**
*   **C**arbohydrate metabolism
*   **P**rotein synthesis & Urea cycle
*   **R**emoval of toxins (Detoxification)
*   **F**at (Lipid) metabolism
*   **O**xidation (Beta-oxidation)
*   **R**BC breakdown (Bilirubin excretion)
*   **E**ndocrine functions
*   **V**itamin & Iron storage
*   **E**xcretion of Bile
*   **R**egeneration (Liver has high regenerative capacity)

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
