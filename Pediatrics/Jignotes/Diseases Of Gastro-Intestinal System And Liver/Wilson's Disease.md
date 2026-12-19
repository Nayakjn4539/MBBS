---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 288
---
# Wilson's Disease

### Wilson's Disease (Hepatolenticular Degeneration)

**Definition**
Wilson's disease is an autosomal recessive inborn error of copper metabolism resulting in the excessive and toxic accumulation of copper in various tissues, predominantly the liver, brain, and [[cornea]].

#### **Etiopathogenesis & Genetics**
*   **Inheritance:** Autosomal recessive trait.
*   **Gene Mutation:** Caused by mutations in the **ATP7B gene** located on **chromosome 13**.
*   **Pathology:** The normal ATP7B protein is an intracellular copper transporter in the liver. A defect in this gene leads to:
    1.  Impaired hepatic excretion of copper into the bile.
    2.  Defective incorporation of copper into **caeruloplasmin** (the major copper-transporting alpha-2 globulin in plasma).
*   **Consequence:** This results in the accumulation of free serum copper and subsequent toxic deposition in target organs, eventually leading to oxidative stress and cellular damage.

> [!warning] Diagram Alert
> Flowchart showing the normal hepatic copper transport pathway and the block at the ATP7B transporter level leading to systemic copper accumulation

#### **Clinical Features**
The disease has a highly variable presentation, typically manifesting between 3 to 50 years of age. 

**1. Hepatic Manifestations**
*   Predominant presentation in the **first decade of life** (children < 10 years).
*   Can present as asymptomatic [[Chronic Liver Disease|hepatomegaly]], acute hepatitis, chronic active hepatitis, or fulminant hepatic failure.
*   Progression can lead to nodular cirrhosis and severe [[portal hypertension]] (splenomegaly, ascites, esophageal varices).

**2. Neurological & Psychiatric Manifestations**
*   Predominant presentation in the **second decade of life** (older children and adolescents).
*   Symptoms are due to copper deposition in the [[basal ganglia]].
*   **Motor symptoms:** Coarse tremors (classic **"wing-beating tremor"**), [[dystonia]], rigidity, dysarthria, dysphonia, drooling, chorea, and gait abnormalities. It can mimic Parkinsonism.
*   **Psychiatric symptoms:** Emotional instability, deterioration in school performance, psychosis, severe depression, personality disturbances, and dementia.

**3. Ophthalmologic Manifestations**
*   **Kayser-Fleischer ring (K-F ring):** A characteristic golden-brown or green discoloration around the corneal limbus. It is caused by copper deposition in Descemet's membrane. It is often absent in children under 7 years of age but is a hallmark of the disease in older patients. 
*   **Sunflower cataract:** A rare, distinct type of cataract caused by copper deposition in the lens.

**4. Renal & Hematologic Manifestations**
*   **Renal:** Copper deposition can cause tubular damage leading to Fanconi syndrome (aminoaciduria, glycosuria, phosphaturia) or renal tubular acidosis (more often proximal than distal).
*   **Hematologic:** Coombs-negative hemolytic anemia (often associated with acute liver failure due to sudden release of massive amounts of copper into the bloodstream).

#### **Diagnosis and Investigations**
*   **Serum Caeruloplasmin:** Markedly **decreased** (usually < 20 mg/dL). *Note: Caeruloplasmin is an acute-phase reactant and may occasionally be falsely normal during active inflammation.*
*   **Urinary Copper Excretion:** Markedly **increased** in a 24-hour urine collection. 
*   **Liver Biopsy:** The **diagnostic gold standard**. It demonstrates an elevated hepatic copper content (typically > 250 Âµg/gram dry weight of liver).
*   **Ophthalmologic Exam:** A slit-lamp examination is required to accurately detect early Kayser-Fleischer rings.
*   **Genetic Testing:** DNA analysis for the ATP7B mutation can confirm the diagnosis and is essential for screening asymptomatic siblings.

#### **Management & Treatment**
The goal of therapy is to remove excess copper and prevent further accumulation. Treatment is lifelong.

**1. Medical Therapy (Chelation)**
*   **[[D-penicillamine]]:** The traditional drug of choice for copper chelation (dose: 500 mg to 2 gm/day). It binds to copper and promotes its rapid urinary excretion. Since it acts as a pyridoxine antagonist, **[[Vitamin B6|Pyridoxine]]** (Vitamin B6) must be supplemented to prevent peripheral neuropathy.
*   **Trientine:** Used as a highly effective alternative chelating agent, particularly for patients who are intolerant to D-penicillamine.

**2. Maintenance & Adjunct Therapy**
*   **Zinc sulfate or Zinc acetate** (100-150 mg/day): Blocks the intestinal absorption of dietary copper by inducing metallothionein in enterocytes. It is frequently used as maintenance therapy once initial de-coppering is achieved or in asymptomatic patients.
*   **Vitamin E:** Administered as an antioxidant adjunct.

**3. Dietary Modifications**
*   **Low-copper diet:** Patients must strictly avoid foods rich in copper, such as liver, shellfish, nuts, cocoa, chocolate, mushrooms, and spinach.

**4. Surgical Therapy**
*   **Liver transplantation:** Indicated for patients presenting with fulminant hepatic failure or end-stage decompensated cirrhosis that is unresponsive to medical therapy. A successful transplant cures the underlying metabolic defect and can reverse both neurologic and biochemical abnormalities.

**5. Family Screening**
*   It is mandatory to screen all siblings of an affected patient with physical exams, liver function tests, serum ceruloplasmin levels, and specific genetic testing to initiate early preventive therapy.

---
**MNEMONIC: WILSON**
**W** - **W**ing-beating tremor
**I** - **I**nherited (Autosomal Recessive, chromosome 13)
**L** - **L**iver involvement (hepatitis, cirrhosis, failure)
**S** - **S**lit-lamp exam for Kayser-Fleischer rings / **S**unflower cataracts
**O** - **O**ut of Caeruloplasmin (low serum levels)
**N** - **N**eurological and psychiatric symptoms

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
