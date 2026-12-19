---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 526
---

# Hartnup's Disease

**Hartnup's disease** (also known as Hartnup disorder) is a rare [[autosomal recessive]] metabolic disorder involving the defective transport of neutral amino acids. It is a classic example of an inborn error of metabolism affecting both renal and intestinal epithelial transport mechanisms.

#### Genetic and Biochemical Defect
* **Genetics:** Inherited as an autosomal recessive trait.
* **Mutated Gene:** Caused by a mutation in the **SLC6A19 gene**. 
* **Defective Protein:** This gene encodes for **B0AT1**, which is the major luminal sodium-dependent neutral amino acid transporter located in the small intestine and renal tubules.
* **Core Defect:** There is defective absorption of neutral amino acids from the intestine and defective reabsorption from the renal proximal tubules. 
* **Key Amino Acid Affected:** While multiple neutral amino acids are malabsorbed, the clinical manifestations are almost entirely due to the deficiency of the essential aromatic amino acid **[[tryptophan]]**.

#### Pathogenesis 
The pathophysiology of the disease is directly tied to the downstream effects of tryptophan depletion:

1. **Decreased Niacin Synthesis:** Normally, tryptophan is a precursor for the endogenous synthesis of **[[Vitamin B3|niacin]]** (Vitamin B3) and subsequently NAD+/NADP+. The inability to absorb tryptophan leads to niacin deficiency, producing symptoms identical to **[[Vitamin B3\|pellagra]]**.
2. **Decreased Serotonin Synthesis:** Tryptophan is also the precursor for the neurotransmitter **[[serotonin]]**. Lack of serotonin contributes to the neurological and psychiatric manifestations.
3. **Bacterial Degradation:** Unabsorbed tryptophan remaining in the intestinal lumen is metabolized by colonic bacteria into **indole compounds** (such as indoleacetic acid and indolepyruvic acid). These toxic byproducts are absorbed into the bloodstream and excreted in the urine. 

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of hartnups disease from defective tryptophan transport to niacin deficiency and indole excretion

#### Clinical Features
Patients with Hartnup's disease can be completely asymptomatic, with symptoms often precipitating only under conditions of poor nutrition, stress, or illness. When symptomatic, it classically presents with the **"3 Ds"** of pellagra:
* **Dermatological:** 
  * **Cutaneous photosensitivity** is the most common presenting complaint.
  * Patients develop a severe, red, scaly pellagra-like skin rash on sun-exposed areas.
* **Neurological/Psychiatric:**
  * **[[Cerebellar ataxia]]** presenting as an unsteady, wide-based gait.
  * Dementia, delayed developmental milestones, hallucinations, and delirium.
* **Gastrointestinal:** 
  * Intermittent [[Epidemiology & control of acute diarrheal disease|diarrhea]].

#### Diagnosis and Investigations
| Test/Finding | Results in Hartnup's Disease |
| :--- | :--- |
| **Urine Amino Acid Profiling** | Massive **aminoaciduria** strictly limited to neutral amino acids. |
| **Obermeyer test** | **Positive**. This test detects the presence of excess indole compounds in the urine resulting from the bacterial degradation of unabsorbed tryptophan. |
| **Blood Plasma** | Low plasma levels of tryptophan and other neutral amino acids. |

#### Treatment and Management
* **Niacin Supplementation:** Oral administration of **nicotinic acid** or **nicotinamide** (50-300 mg/day) rapidly resolves the pellagra-like skin and neurological symptoms by supplying the missing end-product.
* **Dietary Modification:** A high-protein diet is recommended to overcome the deficient transport mechanisms by providing small peptides (di- and tripeptides) which are absorbed through a different, functional transporter (like PEPT1).
* **Sun Protection:** Minimal exposure to sunlight and use of sunscreens to prevent photosensitive dermatitis.
* **Advanced Therapeutics:** Administration of lipid-soluble esters of amino acids, such as **tryptophan ethyl ester**, can bypass the defective transporter and be absorbed directly.

> **Funny & Easy Mnemonic for Hartnup's Disease:**
> Think of **HARTNUP**:
> **H**ereditary (Autosomal Recessive)
> **A**minoaciduria (Neutral amino acids)
> **R**ash (Pellagra-like photosensitivity)
> **T**ryptophan transport defect
> **N**iacin goes down
> **U**nsteady gait (Ataxia)
> **P**ellagra / **P**hotosensitivity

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
