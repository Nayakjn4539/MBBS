---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 534
---

# Citrullinemia

### Overview of Citrullinemia
**Citrullinemia** is a rare, autosomal recessive urea cycle disorder characterized by a severe deficiency in the metabolism of citrulline, leading to the toxic accumulation of [[ammonia]] and citrulline in the blood, cerebrospinal fluid (CSF), and urine. 

### Classification and Biochemical Defects
Citrullinemia is primarily divided into two main types based on the specific molecular and genetic defects involved in the [[Urea Cycle|urea cycle]]:

#### 1. Citrullinemia Type I (Classic Citrullinemia)
* **Defective Enzyme:** Argininosuccinate synthetase (ASS).
* **Mechanism:** Normally, this enzyme catalyzes the ATP-dependent condensation of citrulline with aspartate to form argininosuccinate. An inability to complete this reaction creates a metabolic block, leading to the massive buildup of citrulline and ammonia.
* **Subtypes of ASS Deficiency:**
    * **Type I Variant:** The enzyme exhibits an altered Michaelis constant (a 25-fold elevated Km) for citrulline. Both the liver and [[kidney]] are affected. This is often due to a mutation in the structural gene affecting the catalytic site.
    * **Type II Variant:** The kidney is unaffected, and the residual enzyme in the liver is kinetically normal. This can result from a mutation in a regulator gene leading to absent enzyme activity specifically in the liver.
    * **Type III Variant:** This form is caused by a complete lack of transcription of the ASS gene.

#### 2. Citrullinemia Type II (Adult-Onset Citrullinemia)
* **Defective Protein:** Citrin (an aspartate-glutamate carrier protein).
* **Genetics:** Caused by mutations in the *SLC25A13 gene*.
* **Mechanism:** Citrin is a mitochondrial transport protein responsible for exporting aspartate from the [[mitochondria]] into the [[cytoplasm]]. Because aspartate is an essential substrate (along with citrulline) for the argininosuccinate synthetase reaction, a lack of cytoplasmic aspartate indirectly stalls the enzyme. This secondary disruption of the urea cycle results in the accumulation of citrulline.

> [!warning] Diagram Alert
> Flowchart showing the block in the urea cycle at the conversion of citrulline to argininosuccinate, highlighting the accumulating metabolites (citrulline, ammonia) and deficient metabolites (arginine)

### Pathophysiology
* **Disruption of Nitrogen Disposal:** The primary consequence is the inability to convert highly toxic ammonia into non-toxic urea for excretion.
* **Neurotoxicity:** Severe [[hyperammonemia]] directly damages the central nervous system (CNS).
* **Osmotic Shift:** Excess ammonia is buffered by combining with glutamate to form [[glutamine]]. The massive accumulation of glutamine in the brain creates an osmotic gradient, leading to [[cerebral edema]] and severe encephalopathy.
* **Respiratory Alkalosis:** High levels of ammonia stimulate the respiratory center in the brainstem, causing tachypnea and secondary [[respiratory alkalosis]].

### Clinical Features
| Clinical Form | Age of Onset | Characteristic Signs and Symptoms |
| :--- | :--- | :--- |
| **Neonatal Form (Severe)** | First few days of life | Infants appear normal at birth but rapidly develop lethargy, poor feeding, vomiting, [[hypothermia]], and hyperventilation. Rapid progression to [[seizures]], deep [[coma]], and potentially death if untreated. |
| **Late-Onset/Adult Form** | Childhood to Adulthood | Episodic hyperammonemia triggered by stress, illness, or high-protein meals. Manifests with mental confusion, agitation, combativeness, ataxia, and episodic coma. |
| **Chronic Complications** | Long-term survivors | Progressive mental retardation and learning disabilities. |

### Biochemical Findings and Diagnosis
A definitive diagnosis is usually established through metabolic screening and enzyme or genetic analysis:
* **Blood and CSF Analysis:**
    * Marked elevation of citrulline levels.
    * Severe hyperammonemia.
    * Elevated glutamine and [[alanine]] levels.
    * Decreased or absent levels of [[arginine]] and urea.
* **Urine Analysis:**
    * Massive excretion of citrulline (1 to 2 grams/day), a condition known as citrullinuria.
* **Newborn Screening:** Readily detected via Tandem Mass Spectrometry showing non-specific elevations of amino acids, prominently citrulline.

### Treatment and Management
The primary goal of therapy is to minimize nitrogen load and bypass the defective enzymatic step:
* **Dietary Management:**
    * Strict adherence to a **low-protein diet** administered as frequent small meals to prevent spikes in ammonia.
* **Amino Acid Supplementation:**
    * **Arginine Supplementation:** Providing dietary arginine helps bypass the metabolic block. It supplies ornithine to keep the early steps of the urea cycle functional and specifically enhances the urinary excretion of citrulline (which contains one waste nitrogen atom).
* **Nitrogen Scavengers:**
    * Administration of sodium benzoate or phenylbutyrate. Sodium benzoate covalently binds with [[glycine]] to form hippuric acid, which safely traps nitrogen and is easily excreted in the urine.
* **Acute Crisis Management:**
    * Hemodialysis may be required in acute hyperammonemic emergencies to rapidly clear ammonia from the bloodstream.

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
