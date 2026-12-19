---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 637
---


# Wilson's Disease (Hepatolenticular Degeneration)

Wilson's Disease, also known as hepatolenticular degeneration, is a rare but highly significant inherited metabolic disorder of copper metabolism. It is characterized by the toxic accumulation of [[copper]] in various organs, predominantly the liver, brain, and eyes.

### Aetiology and Genetics
*   **Inheritance Pattern:** Autosomal recessive inheritance.
*   **Genetic Defect:** It is caused by a mutation in the ATP7B gene, which is located on **Chromosome 13**.
*   **Protein Function:** The ATP7B gene encodes for a transmembrane ATPase metal iron transporter localized to the Golgi region of [[Bilirubin Metabolism|hepatocytes]]. 

### Pathogenesis
Normally, the liver maintains copper homeostasis by incorporating excess copper into [[ceruloplasmin]] and excreting the remainder into [[bile]]. 
1. The mutation in the ATP7B gene leads to a functional deficiency of the copper-transporting ATPase.
2. This defect primarily impairs the excretion of copper into the bile.
3. It also prevents the normal incorporation of copper into apoceruloplasmin to form functional ceruloplasmin.
4. Consequently, there is progressive, excessive copper deposition in the hepatocytes.
5. Once the hepatic capacity for copper storage is exceeded, free copper spills over into the circulation and gets deposited in extrahepatic tissues, particularly the [[basal ganglia]] of the brain, the [[cornea]], and the kidneys.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Wilson's Disease from the ATP7B mutation to impaired biliary copper excretion and systemic copper accumulation

### Clinical Features and Organ Involvement
The clinical manifestations reflect the organs where copper accumulates. Patients may present in childhood or young adulthood.

*   **Liver:** 
    *   Manifestations range from asymptomatic [[Chronic Liver Disease|hepatomegaly]] to acute hepatitis, chronic active hepatitis, macronodular cirrhosis, and even fulminant hepatic failure.
*   **Brain:** 
    *   Toxic injury to neurons in the basal ganglia (lenticular nucleus) leads to neuropsychiatric symptoms.
    *   Manifestations include tremors, ataxia, dystonia, and varied psychiatric disturbances.
*   **Eyes:** 
    *   Presence of **Kayser-Fleischer rings** (**KF rings**). These are pathognomonic greenish-brown deposits of copper in Descemet's membrane of the cornea.
*   **Kidneys:** 
    *   Shows fatty change and hydropic change leading to renal tubular dysfunction (e.g., aminoaciduria).
*   **Joints:** 
    *   Premature [[arthritis]] and arthropathy.

### Mnemonic to Remember Wilson's Disease
**WILSON**
*   **W** - **W**ealth of Copper (accumulation)
*   **I** - **I**nherited (Autosomal Recessive, Chromosome 13)
*   **L** - **L**iver involvement (Cirrhosis, Hepatitis)
*   **S** - **S**lurred speech & **S**erous psychiatric/neurological issues (Basal ganglia damage)
*   **O** - **O**cular findings (**Kayser-Fleischer rings**)
*   **N** - **N**ecreased (Decreased) Ceruloplasmin

### Morphologic and Histopathologic Features
#### Gross Morphology
*   The liver often shows a classical **macronodular cirrhosis** pattern in the later stages of the disease. 
*   The cut surface may occasionally display a brownish tint due to massive copper overload.

#### Microscopic Features
*   **Early stage:** The liver exhibits fatty change (steatosis) which can be microvesicular or macrovesicular. There may be focal hepatocyte necrosis and ballooning degeneration.
*   **Late stage:** Progression to chronic hepatitis and eventual cirrhosis with fibrous septa dividing hepatic parenchyma into regenerative nodules.
*   **Intracellular Inclusions:** Hepatocytes may contain **Mallory-Denk bodies** (also known as Mallory hyaline), which are tangled skeins of intermediate filaments visible as dense, eosinophilic perinuclear inclusions.

#### Special Stains for Copper
To confirm the presence of copper deposits in liver biopsy specimens, specific histochemical stains are utilized:
*   **Rhodanine stain**: Stains copper granules red-orange.
*   **Rubeanic acid stain**: Imparts a greenish-black colour to copper.
*   **Orcein stain**: Stains copper-associated proteins dark brown/purple.

> [!warning] Diagram Alert
> Microscopic drawing comparing H&E stain showing Mallory-Denk bodies with a Rhodanine stained slide highlighting red-orange copper granules in hepatocytes

### Laboratory Diagnosis

The biochemical workup is critical for confirming the diagnosis of Wilson's Disease.

| Diagnostic Parameter | Typical Finding in Wilson's Disease | Pathophysiologic Reason |
| :--- | :--- | :--- |
| **Serum Ceruloplasmin** | **Decreased** | Impaired incorporation of copper into apoceruloplasmin inside hepatocytes. |
| **Urinary Copper Excretion** | **Markedly Increased** | Excess free unbound copper in plasma is filtered and excreted by the kidneys. |
| **Liver Copper Content** | **Markedly Increased** | Gold standard for diagnosis (via [[liver biopsy]]); reflects defective biliary excretion. |
| **Total Serum Copper** | **Decreased** (Usually) | Total serum copper is low because the ceruloplasmin-bound fraction (which normally makes up ~90% of circulating copper) is drastically reduced. *Note: The 'free' (unbound) serum copper is actually increased.* |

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
