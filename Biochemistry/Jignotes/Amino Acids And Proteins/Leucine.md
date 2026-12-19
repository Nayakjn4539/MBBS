---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 73
---
# Leucine

### Classification and Chemical Nature
Leucine is a standard, proteinogenic $\alpha$-amino acid with the following distinct chemical and metabolic characteristics:
*   **Structure:** It is an aliphatic, branched-chain amino acid (BCAA). 
*   **Polarity:** It possesses a highly non-polar, hydrophobic side chain.
*   **Nutritional Requirement:** It is a nutritionally [[Amino Acid|essential amino acid]], meaning the human body lacks the complex biosynthetic pathways to create its carbon skeleton, requiring it to be obtained strictly from the diet. 
*   **Metabolic Fate:** It is strictly a ketogenic amino acid. Upon complete degradation, its carbon skeleton yields [[Acetyl-CoA carboxylase|acetyl-CoA]] and acetoacetate, which are strictly precursors for [[ketone bodies]] and lipids, not glucose.

> **Mnemonic for Essential Amino Acids:**
> **PVT TIM HALL** 
> **P**henylalanine, **V**aline, **T**hreonine, **T**ryptophan, **I**soleucine, **M**ethionine, **H**istidine, **A**rginine, **L**eucine, **L**ysine.
> 
> **Mnemonic for Purely Ketogenic Amino Acids:**
> **The Two L's** 
> Only **L**eucine and **L**ysine are exclusively ketogenic.

---

### Catabolism of Leucine
Unlike most amino acids which are metabolized in the liver, the initial catabolism of branched-chain amino acids (Leucine, Isoleucine, Valine) occurs primarily in extrahepatic tissues, especially skeletal muscle. 

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step catabolism of Leucine from Transamination down to Acetyl-CoA and Acetoacetate, including key enzymes and associated disorders.

The degradation pathway follows these specific steps:
1.  **Transamination:** Leucine undergoes transamination catalyzed by branched-chain aminotransferase, donating its amino group to $\alpha$-ketoglutarate to form **$\alpha$-ketoisocaproate**.
2.  **Oxidative Decarboxylation:** $\alpha$-ketoisocaproate is oxidatively decarboxylated by the mitochondrial branched-chain alpha-keto acid dehydrogenase complex to form **isovaleryl-CoA**. This crucial rate-limiting enzyme complex requires five coenzymes: Thiamine pyrophosphate (TPP), Lipoic acid, CoA, FAD, and NAD+.
3.  **Dehydrogenation:** Isovaleryl-CoA is dehydrogenated by isovaleryl-CoA dehydrogenase to yield **$\beta$-methylcrotonyl-CoA**.
4.  **Carboxylation:** $\beta$-methylcrotonyl-CoA is carboxylated (a biotin-dependent reaction) to form **$\beta$-methylglutaconyl-CoA**.
5.  **Hydration:** $\beta$-methylglutaconyl-CoA undergoes hydration to form **[[HMG-CoA reductase|HMG-CoA]]** ($\beta$-hydroxy-$\beta$-methylglutaryl-CoA). 
6.  **Cleavage (Final Step):** HMG-CoA is cleaved to yield one molecule of **acetyl-CoA** and one molecule of **acetoacetate**. 
    *   *Note:* HMG-CoA is also a critical intermediate/precursor for [[cholesterol]] biosynthesis and [[ketogenesis]].

---

### Associated Metabolic Disorders

Defects in the enzymes responsible for the degradation of Leucine lead to severe, often life-threatening inborn errors of metabolism.

#### 1. [[Maple Syrup Urine Disease]] (MSUD)
*   **Enzyme Defect:** Deficiency or decreased activity of the branched-chain alpha-keto acid dehydrogenase complex. 
*   **Pathogenesis:** This block prevents the oxidative decarboxylation of all three branched-chain amino acids. Consequently, Leucine, [[Isoleucine]], [[Valine]], and their corresponding $\alpha$-keto acids accumulate to toxic levels in the blood, cerebrospinal fluid, and urine. 
*   **Clinical Presentation:** 
    *   Presents in early infancy (neonatal period) with feeding difficulties, lethargy, abnormal muscle tone, and severe metabolic acidosis. 
    *   Progresses rapidly to seizures, coma, intellectual disability, and can be fatal if untreated.
    *   The urine acquires a characteristic **burnt sugar or maple syrup odor** due to the accumulated branched-chain $\alpha$-keto acids.
*   **Diagnosis:** Elevated plasma and urine levels of BCAAs; positive DiNitro Phenyl Hydrazine (DNPH) test and Rothera's test. 
*   **Treatment:** Strict dietary restriction of branched-chain amino acids alongside high-dose thiamine supplementation (for thiamine-responsive variants). 

#### 2. [[Aliphatic Amino Acids|Isovaleric Acidemia]]
*   **Enzyme Defect:** Deficiency of isovaleryl-CoA dehydrogenase.
*   **Pathogenesis:** Blocks the breakdown of isovaleryl-CoA to $\beta$-methylcrotonyl-CoA specifically in the Leucine catabolic pathway.
*   **Clinical Presentation:** Patients present with neurological disturbances, severe metabolic acidosis, and intellectual disability. A hallmark clinical sign is the characteristic odor of **"sweaty feet"** emitting from the patient and their urine, caused by the accumulation of isovaleric acid.
*   **Treatment:** Dietary restriction of Leucine. 

### Summary Table of Leucine-Related Disorders
| Disorder | Defective Enzyme | Accumulated Metabolites | Characteristic Feature |
| :--- | :--- | :--- | :--- |
| **Maple Syrup Urine Disease** | Branched-chain alpha-keto acid dehydrogenase complex | Leucine, Isoleucine, Valine, and their $\alpha$-keto acids | "Burnt sugar" or "Maple syrup" urine odor, |
| **Isovaleric Acidemia** | Isovaleryl-CoA dehydrogenase | Isovaleric acid | "Sweaty feet" odor,, |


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
