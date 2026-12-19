---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 355
---
# Organic Aciduria

### Organic Acidurias

[[Organic Aciduria#Organic Acidurias|Organic acidurias]] are a heterogeneous group of [[inborn errors of metabolism]] characterized by the abnormal accumulation of organic acids in body tissues and their subsequent excessive excretion in the urine. In the context of lipid metabolism, these disorders primarily involve defects in the enzymes responsible for the [[beta-oxidation of fatty acids]], as well as the catabolism of branched-chain amino acids and intermediates of the [[citric acid cycle]].

#### Pathophysiology and General Clinical Features
When an enzyme involved in lipid or amino acid catabolism is deficient, specific toxic organic acid intermediates accumulate upstream of the metabolic block.
*   **Onset:** Typically present in early infancy.
*   **Clinical Presentation:** Patients commonly exhibit [[metabolic acidosis]], severe vomiting, lethargy, [[Lower Motor Neurons|hypotonia]], convulsions, and coma. 
*   **Prognosis:** Can be fatal in infancy. Survivors often suffer from severe mental retardation and physical delays.
*   **Diagnosis:** Confirmed by detecting specific organic acids in the urine using gas chromatography-mass spectrometry (GC-MS) and identifying elevated blood acylcarnitine profiles.

> [!warning] Diagram Alert
> Flowchart showing the blockade in beta-oxidation or branched-chain amino acid degradation leading to the accumulation of specific organic acids in the blood and their spillover into the urine

#### Major Types of Organic Acidurias 

| Disorder | Deficient Enzyme | Key Clinical & Biochemical Features |
| :--- | :--- | :--- |
| **Medium Chain Acyl-CoA Dehydrogenase (MCAD) deficiency** | Medium chain acyl-CoA dehydrogenase | Acidosis, hyperammonemia, profound nonketotic hypoglycemia, [[fatty liver]], dicarboxylic aciduria |
| **Long Chain Acyl-CoA Dehydrogenase (LCAD) deficiency** | Long chain acyl-CoA dehydrogenase | Nonketotic hypoglycemia, low blood carnitine, elevated acylcarnitine |
| **Methylmalonic aciduria** | Methylmalonyl-CoA mutase (or [[Vitamin B12]] deficiency) | Ketoacidosis, hypotonia, hypoglycemia, hyperammonemia, hyperuricemia |
| **Propionic acidemia** | Propionyl-CoA carboxylase | Ketoacidosis, severe hypotonia, vomiting, lethargy |
| **Glutaric aciduria** | Glutaryl-CoA dehydrogenase | Ketoacidosis, convulsions, progressive neurological defects, [[cerebral palsy]] |

---

### Focus: Medium Chain Acyl-CoA Dehydrogenase (MCAD) Deficiency

MCAD deficiency is the second most common [[Inborn errors of metabolism\|inborn error of metabolism]] (incidence ~1 in 2,500 live births) and the most clinically significant disorder of [[Hepatic Fatty Acid Oxidation|fatty acid oxidation]].

#### Biochemical Defect
*   Failure to oxidize **medium-chain fatty acids** (C8 to C14). 
*   Medium-chain acyl-CoAs accumulate and are shunted into alternative pathways, such as **omega-oxidation**, leading to the production of **dicarboxylic acids** (C6–C10 ω-dicarboxylic acids).

#### Key Clinical Manifestations
1.  **Nonketotic Hypoglycemia:** 
    *   Fasting normally triggers lipolysis and [[beta-oxidation]] for energy. In MCAD, beta-oxidation stops at medium-chain fatty acids. 
    *   **Why Hypoglycemia?** The lack of fatty acid oxidation deprives the liver of [[Adenosine Triphosphate|ATP]] needed to drive [[gluconeogenesis]]. Additionally, the lack of Acetyl-CoA (the end product of beta-oxidation) removes the essential allosteric activator of Pyruvate carboxylase, further halting gluconeogenesis.
    *   **Why Nonketotic?** The impaired production of Acetyl-CoA means there is insufficient substrate for [[ketogenesis]]. Thus, [[ketone bodies]] are absent (a negative Rothera's test).
2.  **[[Sudden Infant Death Syndrome]] (SIDS):** Often implicated in unexpected infant deaths (cradle death), especially when an overnight fast or minor illness (like a stomach virus) depletes [[glycogen]] stores and forces reliance on impaired fat metabolism.
3.  **Dicarboxylic aciduria:** Excretion of medium-chain dicarboxylic acids in the urine.
4.  **Blood markers:** Elevated C8-C10 acylcarnitine levels.

> **Mnemonic for MCAD Deficiency:**
> **M** - Missing **M**eals is fatal (Fasting intolerance)
> **C** - **C**oma / **C**onvulsions / **C**radle death (SIDS)
> **A** - **A**bsent ketones (Nonketotic hypoglycemia)
> **D** - **D**icarboxylic aciduria

#### Management of Organic Acidurias (Especially FA Oxidation Defects)
*   **Dietary Modification:** Frequent feedings to strictly avoid fasting. A diet high in carbohydrates and low in fat is crucial.
*   **Acute Crisis Management:** Intravenous [[glucose]] administration to correct hypoglycemia and suppress lipolysis.
*   **Cofactor Therapy:** Supplementation with oral carnitine (to replenish lost carnitine excreted as acylcarnitines and aid in toxic substrate removal) and specific vitamins (e.g., Vitamin B12 for methylmalonic aciduria).
*   **Substrate Removal:** Using medications or dialytic therapies in acute decompensation to remove circulating toxic metabolites. 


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
