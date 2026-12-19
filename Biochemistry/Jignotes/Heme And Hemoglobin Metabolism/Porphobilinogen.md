---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 555
---
# Porphobilinogen

### Introduction to Porphobilinogen
Porphobilinogen (PBG) is an essential, colorless monopyrrole intermediate in the biosynthesis of [[heme]], which serves as the prosthetic group for [[hemoglobin]], [[myoglobin]], and [[cytochromes]]. 

> [!warning] Diagram Alert
> Flowchart illustrating the synthesis of porphobilinogen from delta-aminolevulinic acid and its subsequent conversion to hydroxymethylbilane

### Biosynthesis of Porphobilinogen
The formation of porphobilinogen is the second major stage in the heme synthesis pathway:
* **Precursors:** Two molecules of delta-aminolevulinic acid (ALA) condense to form one molecule of porphobilinogen.
* **Enzyme:** This reaction is catalyzed by the enzyme [[ALA dehydratase]] (also known as porphobilinogen synthase).
* **Subcellular Location:** This biosynthetic step occurs in the [[cytosol]].
* **Enzyme Properties & Inhibitors:** ALA dehydratase is a zinc-containing enzyme. It is highly sensitive to inhibition by heavy metals, particularly [[lead]]. 
* **Clinical Correlation:** In [[lead poisoning]], the inhibition of ALA dehydratase prevents the formation of porphobilinogen, leading to a massive accumulation and increased urinary excretion of delta-aminolevulinic acid.

### Metabolic Fate of Porphobilinogen
* **Condensation:** Four molecules of porphobilinogen condense head-to-tail to form a linear tetrapyrrole known as hydroxymethylbilane (HMB). 
* **Ammonia Release:** During this condensation process, 4 molecules of ammonia ($NH_3$) are eliminated.
* **Enzyme:** The reaction is catalyzed by the cytosolic enzyme hydroxymethylbilane synthase (also historically called porphobilinogen deaminase or uroporphyrinogen I synthase).
* **Subsequent Steps:** Hydroxymethylbilane undergoes cyclization to form uroporphyrinogen III, which eventually continues down the pathway to form protoporphyrin IX and ultimately heme.

### Clinical Significance: Porphyrias
Defects in the enzymes of the heme biosynthetic pathway lead to a group of metabolic disorders known as [[porphyrias]]. 

#### Acute Intermittent Porphyria (AIP)
[[Acute intermittent porphyria]] is the most common acute hepatic porphyria and is directly related to the accumulation of PBG.
* **Enzyme Defect:** Partial deficiency of hydroxymethylbilane synthase (or porphobilinogen deaminase).
* **Inheritance:** Autosomal dominant.
* **Pathogenesis:** The enzyme block causes a relative deficiency of intracellular heme. This removes the negative feedback on [[ALA synthase]] (the rate-limiting enzyme), leading to its induction and the subsequent massive overproduction and accumulation of both porphobilinogen and delta-aminolevulinic acid.
* **Clinical Features:**
  * **Acute abdominal pain:** The most common presenting symptom, often accompanied by nausea and constipation.
  * **Neuropsychiatric symptoms:** Agitation, hallucinations, confusion, and peripheral neuropathy.
  * **Cardiovascular abnormalities:** Tachycardia and hypertension.
  * **No Photosensitivity:** Because the enzyme block occurs *before* the closure of the porphyrin ring, no photoreactive tetrapyrroles accumulate. Therefore, patients with AIP do not develop skin blistering or photosensitivity.
* **Precipitating Factors:** Attacks are usually triggered by factors that induce [[cytochrome P450]] synthesis, which depletes the hepatic heme pool. Triggers include drugs (e.g., [[barbiturates]], sulfonamides), alcohol, infections, and starvation/fasting.

> **Mnemonic for Acute Intermittent Porphyria:** Remember the **"5 Ps"**
> * **P**ain in abdomen (severe)
> * **P**olyneuropathy
> * **P**sychological abnormalities
> * **P**ort-wine colored urine
> * **P**recipitated by drugs

### Laboratory Diagnosis of Elevated Porphobilinogen
Because porphobilinogen and delta-aminolevulinic acid are colorless, their presence in the urine presents with unique diagnostic characteristics:
* **Urine Color Change:** Freshly voided urine from an AIP patient may appear normal. However, upon standing and exposure to light and air, the accumulated porphobilinogen undergoes spontaneous photo-oxidation and polymerization to form dark-colored pigments (porphobilin and porphyrin). The urine characteristically turns a **dark red or port-wine color**.
* **Ehrlich's Test:** Porphobilinogen reacts with Ehrlich's reagent (p-dimethylaminobenzaldehyde) to form a red-colored aldehyde complex.
* **Watson-Schwartz Test:** This test is crucial for differentiating porphobilinogen from urobilinogen (which also yields a positive Ehrlich's test). 
  * The red complex formed by PBG is **insoluble in chloroform**.
  * The red complex formed by urobilinogen is soluble and gets extracted into the chloroform layer.
  * Therefore, if the red color remains in the aqueous phase after chloroform extraction, it constitutes a positive test for PBG.
* **Hoesch Test:** Another specific biochemical test utilized to detect the presence of PBG in the urine.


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
