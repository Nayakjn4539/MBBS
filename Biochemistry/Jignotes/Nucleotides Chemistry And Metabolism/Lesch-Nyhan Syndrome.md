---
status: pending
tags: []
subject: Biochemistry
topic: Nucleotides Chemistry And Metabolism
up: 714
---
# Lesch-Nyhan Syndrome

Lesch-Nyhan Syndrome is a rare, severe, X-linked recessive disorder of purine metabolism. It is characterized by a complete deficiency of the enzyme hypoxanthine-guanine phosphoribosyltransferase (HGPRTase), which is a critical component of the purine salvage pathway. 

#### Biochemical Defect and Pathophysiology

Normally, the body recycles purine bases to conserve energy rather than synthesizing them entirely from scratch. HGPRTase catalyzes the conversion of hypoxanthine to inosine monophosphate (IMP) and guanine to guanosine monophosphate (GMP), utilizing 5-phosphoribosyl-1-pyrophosphate (PRPP) as the ribose-phosphate donor.

In Lesch-Nyhan Syndrome, the absence of HGPRTase leads to a cascade of biochemical derangements:

1. **Failure of Purine Salvage:** Hypoxanthine and guanine cannot be salvaged and are instead degraded into [[Uric Acid Synthesis Inhibitors|uric acid]].
2. **Accumulation of PRPP:** Because PRPP is not being consumed by the salvage pathway, its intracellular levels rise significantly.
3. **Loss of Feedback Inhibition:** The failure to produce [[Nucleotide|IMP]] and GMP via salvage removes the normal negative feedback inhibition on the enzyme PRPP glutamyl amidotransferase (the rate-limiting enzyme of de novo purine synthesis).
4. **Massive Overproduction of Purines:** The combination of elevated PRPP (excess substrate) and decreased IMP/GMP (decreased inhibitors) drives de novo purine synthesis into overdrive.
5. **Severe Hyperuricemia:** The excessively synthesized purines are ultimately degraded, leading to a massive overproduction of uric acid. 

*Why is the brain so severely affected?* 
The brain lacks the enzymes required for efficient de novo purine synthesis and relies almost entirely on the purine salvage pathway for its supply of purine nucleotides. The lack of HGPRTase severely depletes the brain of necessary nucleotides, which is believed to impair dopaminergic pathways and cause the profound neurological symptoms seen in the disease.

> [!warning] Diagram Alert
> flowchart showing the biochemical defect in Lesch-Nyhan syndrome, illustrating the block in HGPRTase, the consequent accumulation of PRPP, the loss of feedback inhibition by IMP/GMP, and the resulting massive increase in de novo purine synthesis leading to uric acid production

#### Clinical Features

Patients are typically normal at birth, but symptoms manifest within the first two years of life (often by 6 months). The clinical presentation can be divided into three major categories:

* **Neurological and Behavioral Symptoms:**
  * **Compulsive self-mutilation:** This is the hallmark feature. Patients exhibit bizarre, irresistible urges to bite their own lips, tongue, and fingers. 
  * **Intellectual disability:** Significant cognitive deficits and developmental delay.
  * **Motor dysfunction:** Spasticity, hyperreflexia, choreoathetosis, and [[dystonia]] (resembling [[cerebral palsy]]).
* **Metabolic and Renal Symptoms (due to [[Gout and Hyperuricemia|Hyperuricemia]]):**
  * **Uric acid nephrolithiasis (kidney stones):** Can present early as "orange sand" or pink/yellow-brown crystals in the infant's diaper.
  * **[[Gouty arthritis]]:** Deposition of monosodium urate crystals in joints leading to acute inflammation.
  * **Tophi:** Urate crystal deposition in soft tissues.
  * Progressive [[Acute renal failure|renal failure]] if left untreated.
* **Hematologic Symptoms:**
  * **[[Megaloblastic anemia]]:** Occurs because the regeneration of purine nucleotides (required for [[DNA Replication|DNA synthesis]] and cell division) is blocked.

#### Diagnosis

The diagnosis is suspected based on the classic clinical triad: hyperuricemia, neurological deficits, and self-mutilation. 

| Diagnostic Test | Expected Findings |
| :--- | :--- |
| **Serum Uric Acid** | Markedly elevated |
| **Urine Uric Acid** | Elevated (high uric acid to creatinine ratio) |
| **HGPRTase enzyme assay** | <1% to 2% of normal activity (typically measured in [[Red Cells\|erythrocytes]] or cultured [[Scleroderma\|fibroblasts]]) |
| **Genetic Testing** | Mutation in the *HPRT1* gene on the [[Abnormal sex chromosome Constitutions\|X chromosome]] |

#### Treatment and Management

There is currently no cure for the neurological defects of Lesch-Nyhan Syndrome, but the metabolic complications can be managed.

* **Allopurinol:** A xanthine oxidase inhibitor used to decrease uric acid production. This prevents gout, [[urolithiasis]], and [[urate nephropathy]]. 
  * *Important Note:* Allopurinol does **not** improve the neurological or behavioral symptoms because it does not correct the underlying purine nucleotide deficiency in the brain.
* **Alkalinization of urine:** Using oral bicarbonate or [[citrate]] to increase the solubility of uric acid and prevent stone formation.
* **Aggressive Hydration:** High fluid intake to flush out uric acid.
* **Supportive Care:** Use of physical restraints, mouth guards, or tooth extraction to prevent severe self-mutilation. Medications like [[Dopamine Precursor - Levodopa|levodopa]] or [[botulinum toxin]] have been tried for motor symptoms with limited success.

#### Easy to Remember Mnemonic

Use the word **LESCH** or **HGPRT** to remember the key features:

**H** - **H**yperuricemia 
**G** - **G**out
**P** - **P**issed off (Aggression, Self-mutilation)
**R** - **R**etardation (Intellectual disability)
**T** - **T**one abnormalities (Dystonia, choreoathetosis)

*OR*

**L** - **L**ip biting (Self-mutilation)
**E** - **E**levated Uric Acid
**S** - **S**pasticity and motor deficits
**C** - **C**ognitive impairment
**H** - **H**GPRTase deficiency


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
