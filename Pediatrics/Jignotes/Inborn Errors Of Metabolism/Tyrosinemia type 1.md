---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Metabolism
up: 459
---


# Tyrosinemia Type 1 (Hepatorenal Tyrosinemia)

### Overview and Genetics
Tyrosinemia type 1 is a rare, severe autosomal recessive disorder of tyrosine metabolism. 
*   **Enzyme Defect:** It is caused by a deficiency of the enzyme fumarylacetoacetate hydrolase (FAH). 
*   **Gene:** Encoded by the FAH gene.
*   **Pathogenesis:** The enzyme block leads to the accumulation of toxic downstream metabolites, primarily fumarylacetoacetate and succinylacetone, which cause progressive damage to the liver, kidneys, and peripheral nervous system. 

> [!warning] Diagram Alert
> Flowchart of the tyrosine degradation pathway illustrating the enzymatic block at fumarylacetoacetate hydrolase (FAH) and the consequent accumulation of fumarylacetoacetate and succinylacetone, along with the therapeutic block introduced by NTBC at the 4-hydroxyphenylpyruvate dioxygenase step

---

### Clinical Features
The clinical presentation is broadly divided into acute (infantile) and chronic forms, with varying degrees of multi-organ involvement affecting the liver, kidneys, and nervous system. 

#### 1. Hepatic Manifestations
*   **Acute Infantile Form:** Classically presents in young infants with severe [[Chronic Liver Disease|liver disease]]. Symptoms include [[failure to thrive]], vomiting, diarrhea, hepatomegaly, jaundice, [[ascites]], and [[Hypoglycemia in neonate|hypoglycemia]].
*   **Coagulopathy:** A severe bleeding diathesis is common, manifesting as bruising, [[hematemesis]], melaena, and [[hematuria]]. 
*   **Chronic Complications:** If untreated, children who survive the first year often develop hepatic cirrhosis and face an extremely high risk (>50%) of developing [[hepatocellular carcinoma]] (hepatoma) in later life.

#### 2. Renal Manifestations
*   **Renal Tubular Dysfunction:** Especially prominent in children older than 6 months. 
*   **Metabolic Consequences:** Manifests as hypophosphatemic rickets and generalized aminoaciduria. 

#### 3. Neurologic Crises
*   Untreated children can experience repeated, often unrecognized, neurologic crises lasting 1 to 7 days.
*   **Symptoms:** Altered mental status, severe [[Chronic abdominal pain|abdominal pain]], acute [[Inherited Peripheral Neuropathy\|peripheral neuropathy]], and autonomic dysfunction.
*   **Respiratory Failure:** May occur during these crises, necessitating mechanical ventilation.

*Without treatment, death usually occurs before the age of 10 years, typically resulting from liver failure, neurologic crisis, or hepatocellular carcinoma.*

---

### Diagnosis and Investigations

A high index of suspicion is required when an infant presents with gross liver dysfunction accompanied by a coagulopathy.

| **Diagnostic Modality** | **Key Findings** |
| :--- | :--- |
| **Biochemical Markers** | Elevated plasma levels of [[tyrosine]], [[methionine]], and [[phenylalanine]]. |
| **Pathognomonic Marker** | Presence of high succinylacetone in blood or urine is definitively diagnostic. Analyzed via urine gas chromatography and mass spectroscopy (GC-MS). |
| **Tumor Markers** | Markedly elevated serum [[Alpha Fetoprotein\|alpha-fetoprotein]] (AFP), often averaging 160,000 ng/mL (Normal for 1-3 months: <1000 ng/mL). |
| **Molecular/Genetic Testing** | Confirmatory diagnosis is achieved via Sanger sequencing or Next Generation Sequencing (NGS) of the FAH gene. |

---

### Management and Treatment

Management involves a combination of targeted pharmacotherapy, dietary modification, and surgical intervention when necessary.

#### 1. Medical Therapy
*   **Drug of Choice:** Nitisinone (NTBC; 2-(2-nitro-4 trifluoromethyl-benzoyl)-1,3-cyclohexanedione).
*   **Dosage:** Initiated orally at 1 mg/kg/day.
*   **Mechanism of Action:** Nitisinone blocks tyrosine degradation early in the pathway by inhibiting the enzyme 4-hydroxyphenylpyruvate dioxygenase. This prevents the synthesis of the highly toxic metabolites, fumarylacetoacetate and succinylacetone. 
*   **Outcome:** Drastically improves survival, resolves liver/kidney dysfunction, and significantly reduces the risk of hepatocellular carcinoma.

#### 2. Dietary Modification
*   Because NTBC blocks an earlier step, it causes a secondary build-up of tyrosine in the blood (which could lead to symptoms mimicking Tyrosinemia type 2). 
*   Therefore, patients strictly require a specific diet low in tyrosine and phenylalanine.

#### 3. Surgical Intervention
*   **Liver transplantation:** Indicated if the patient presents with end-stage liver failure, suspected or confirmed hepatocellular carcinoma, or failure to respond clinically to NTBC therapy. 

---

### Mnemonic for Tyrosinemia Type 1
**CATCH FAH**
*   **C**oagulopathy / **C**irrhosis
*   **A**scites / **A**lpha-fetoprotein elevated
*   **T**yrosine elevated / **T**oxic neuropathy
*   **C**arcinoma (Hepatocellular carcinoma)
*   **H**ypophosphatemic rickets
*   *Due to* **FAH** (Fumarylacetoacetate hydrolase) deficiency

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
