---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Metabolism
up: 470
---

# Peroxismal disorders

### **Question: [Context: Inborn Errors Of Metabolism] Peroxismal disorders**

### **Overview of Peroxisomes and Their Functions**
Peroxisomes are subcellular organelles present in every body cell except the mature [[Hemoglobin|erythrocyte]]. They do not contain their own DNA and are entirely under the control of nuclear genes. Peroxisomes are particularly abundant in tissues that are highly active in [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]]. 

**Major Peroxisomal Functions:**
*   **$\beta$-oxidation:** Breakdown of very long-chain fatty acids (VLCFAs) with a carbon chain length $\ge$ 24, pristanic acid, and cholestanoate compounds (which are intermediates in the biosynthesis of [[bile acids]]).
*   **Synthesis:** Production of [[plasmalogens]].
*   **Oxidation:** Metabolism of phytanic acid (a branch-chain fatty acid derived from chlorophyll metabolism).
*   **Detoxification:** Glycolate detoxification, which prevents the formation of oxalate.

*Mnemonic to remember peroxisomal functions:* **V P P G** (Very Potent Peroxisome Glycolysis)
*   **V** = Very long-chain fatty acids ($\beta$-oxidation)
*   **P** = Plasmalogens (synthesis)
*   **P** = Phytanic acid (oxidation)
*   **G** = Glycolate (detoxification)

---

### **Classification of Peroxisomal Disorders**
Peroxisomal disorders can be broadly divided into two major pathophysiological categories: 
1. **Disorders of peroxisomal biogenesis or importation:** Caused by defects in the transfer of proteins from the cytosol into the peroxisomes due to mutations in genes coding for peroxins (PEX). 
2. **Disorders of individual peroxisomal enzymes:** Structural biogenesis is normal, but a specific enzyme within the peroxisome is deficient.

A more detailed, three-tier classification is often utilized clinically:

| Group | Pathogenesis | Specific Disorders |
| :--- | :--- | :--- |
| **Group 1** | Reduction or absence of functional peroxisomes (Peroxisome deficiency disorders). | [[Peroxisomes\|Zellweger syndrome]], Neonatal adrenoleukodystrophy, Infantile Refsum disease, Hyperpipecolic acidaemia |
| **Group 2** | Loss of multiple peroxisomal functions and structure in fibroblasts. | Rhizomelic chondrodysplasia punctata, Zellweger-like syndrome |
| **Group 3** | Impairment of a single peroxisomal function with normal peroxisomal structure. | **$\beta$-oxidation defects:** X-linked adrenoleukodystrophy, Acyl-CoA oxidase deficiency, Bifunctional protein deficiency, Peroxisomal thiolase deficiency<br>**Other defects:** [[Primary hyperoxaluria type I]], Acatalasaemia, Glutaryl oxidase deficiency |

> [!warning] Diagram Alert
> Flowchart dividing Peroxisomal Disorders into Biogenesis Defects (Zellweger spectrum) and Single Enzyme Defects (X-ALD), branching into their specific clinical syndromes

---

### **Specific Peroxisomal Disorders**

#### **1. Disorders of Peroxisomal Biogenesis (Zellweger Spectrum)**
These conditions share an autosomal recessive inheritance pattern and arise from mutations in *PEX* genes. 

*   **Zellweger syndrome:** A lethal disease characterized by severe hypotonia and typical craniofacial abnormalities (e.g., high domed forehead). Patients exhibit severe developmental delay, neurosensory defects, and progressive oculomotor dysfunction, often related to underlying neuronal migration disorders. Visceral involvement includes progressive liver dysfunction and distinct chondrodysplasia calcificans of the patellae and acetabulum.
*   **Neonatal adrenoleukodystrophy:** Presents with progressive demyelination of the cerebral hemispheres, cerebellum, and brainstem, accompanied by perivascular lymphocytic infiltration, neuronal migration disturbances, and adrenal atrophy.
*   **Infantile Refsum disease:** Manifests with developmental delay, [[Retinitis Pigmentosa and Night Blindness|retinitis pigmentosa]], failure to thrive, and hypocholesterolaemia. 
*   **Rhizomelic chondrodysplasia punctata (RCDP):** An autosomal recessive disorder featuring short stature, typical facial appearance, and joint contractures. Radiological examination characteristically shows stippling of the epiphyses in infancy and severe extra-epiphyseal calcifications in later life.

*Mnemonic for Zellweger Syndrome features:* **C H E E S E**
*   **C**raniofacial abnormalities (high forehead)
*   **H**ypotonia (severe)
*   **E**ye/Ear (neurosensory) defects
*   **E**ncephalopathy (neuronal migration defects)
*   **S**keletal (chondrodysplasia calcificans)
*   **E**nlarged liver/dysfunction

#### **2. Single Enzyme Defects: X-Linked Adrenoleukodystrophy (ALD)**
ALD is an X-linked recessive disorder and is the most prominent single-enzyme peroxisomal defect. 
*   **Pathophysiology:** A defect in the *ABCD1* gene (located on chromosome Xq28) causes deficient peroxisomal degradation of VLCFAs, leading to their toxic accumulation in tissues.
*   **Clinical Variants:**
    *   **Childhood Cerebral Form:** Typically affects males between 4 and 10 years of age. Initial manifestations include worsening school performance, attention deficit, hyperactivity, and emotional lability. This rapidly progresses to auditory and visual disturbances, seizures (often the initial manifestation), increasing spasticity, paralysis, and eventually death. Clinical [[adrenal insufficiency]] (Addison disease) usually becomes apparent *after* the onset of cerebral symptoms.
    *   **Adrenomyeloneuropathy:** A milder variant presenting in late adolescence or adulthood. It is characterized by progressive paraparesis secondary to long tract degeneration in the spinal cord.
*   **Diagnosis:** 
    *   Elevated plasma levels of VLCFAs are diagnostic for patients and can identify 85% of female carriers. Because ALD can mimic other causes, VLCFA analysis is recommended in all male patients presenting with Addison disease.
    *   Mutation analysis is the most reliable method for identifying carriers.
    *   MRI brain typically demonstrates characteristic, symmetrical demyelination predominantly in the parieto-occipital areas and the splenium of the [[corpus callosum]].
*   **Treatment:** 
    *   Corticosteroid replacement therapy is required for those with adrenal insufficiency.
    *   Bone marrow transplantation (BMT) can be curative but is only indicated for mildly affected patients early in the disease course. BMT is *not* indicated if the MRI brain is normal.
    *   The therapeutic role of Lorenzo oil remains controversial.
    *   [[Gene therapy and application of genetics in medicine|Gene therapy]] is currently being explored as an experimental and potential cure for X-linked ALD.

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
