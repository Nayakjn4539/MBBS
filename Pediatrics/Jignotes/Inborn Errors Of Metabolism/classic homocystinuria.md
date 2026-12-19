---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Metabolism
up: 462
---

# Classic Homocystinuria

## Aetiology and Pathogenesis
Classic homocystinuria is a rare [[Inborn errors of metabolism|inborn error of metabolism]] affecting sulfur-containing amino acids, with an estimated incidence of 1 in 350,000.
*   **Inheritance:** Autosomal recessive.
*   **Enzyme Defect:** Deficiency of the enzyme cystathionine beta-synthase (CBS).
*   **Pathophysiology:** Under normal conditions, cystathionine beta-synthase catalyzes the condensation of [[One-Carbon Metabolism|homocysteine]] (a derivative of the essential amino acid [[methionine]]) with [[serine]] to form cystathionine. 
*   **Metabolic Consequences:** The enzymatic block leads to:
    *   Accumulation of homocysteine in the blood and tissues.
    *   Excretion of oxidized homocysteine (homocystine) in the urine.
    *   Elevated blood levels of methionine.
    *   Grossly reduced levels of cystathionine in the brain.
    *   Subsequent deleterious effects on the [[central nervous system]], vascular system, skin, joints, and skeleton.

## Clinical Variants
The disease presents worldwide in two distinct clinical types based on the patient's response to vitamin B6 therapy:
1.  **B6-responsive homocystinuria:** Accounts for approximately 50% of cases. It is typically a milder variant of the disease and carries a better overall prognosis.
2.  **B6-non-responsive homocystinuria:** The remaining 50% of patients do not respond to pyridoxine. This variant usually exhibits a more severe clinical course and is more often detected during early neonatal screening.

## Clinical Features
Although infants are generally normal at birth, clinical features begin to emerge, with the usual age of presentation being 3 to 4 years. The disease predominantly affects four major organ systems:

### 1. Central Nervous System
*   Developmental delay and [[Somatotropes|intellectual disability]] (though a significant proportion of patients may develop normal intelligence).
*   [[Seizures]] and various psychiatric problems.
*   Extrapyramidal signs such as [[dystonia]].

### 2. Ocular Manifestations
*   **[[Ectopia lentis]]:** Downward subluxation/dislocation of the lens is a hallmark sign, typically occurring by 8 years of age. It leads to poor vision and astigmatism.
*   Severe [[myopia]].
*   Secondary glaucoma can manifest as a complication of lens dislocation.

### 3. Skeletal System
*   Tall stature and a marfanoid habitus (resembling Marfan syndrome).
*   Arachnodactyly (abnormally long and slender fingers).
*   Genu valgum (knock knees) and [[pes cavus]] (high arches).
*   Chest wall deformities like pectus carinatum (pigeon chest) or pectus excavatum (funnel chest).
*   Irregular epiphyses and vertebral changes.
*   [[Osteoporosis]].

### 4. Vascular System
*   **Thromboembolism:** Propensity for thrombus formation in both arteries and veins. This is the most critical complication and the major cause of early morbidity and mortality.

### 5. Other Features
*   **Skin/Hair:** Fair hair, hypopigmentation, malar flush, and livido reticularis.
*   **Gastrointestinal:** [[Acute Pancreatitis|Pancreatitis]].

### Differentiating Homocystinuria from Marfan Syndrome
Because of the marfanoid habitus, homocystinuria closely resembles [[Marfan syndrome]]. However, key differences exist:

| Feature | [[One-Carbon Metabolism\|Homocystinuria]] | Marfan Syndrome |
| :--- | :--- | :--- |
| **Inheritance** | Autosomal recessive | Autosomal dominant |
| **Lens Dislocation** | Downward | Upward |
| **Intellect**| Intellectual disability often present | Normal |
| **Vascular** | High tendency for thromboembolism | Aortic root dilation/dissection; no thrombotic tendency |
| **Bone Density** | Osteoporosis present | Normal |

> [!warning] Diagram Alert
> table comparing clinical features of homocystinuria and marfan syndrome

> **Mnemonic for distinguishing Homocystinuria from Marfan Syndrome:**
> In Homocystinuria, things go **DOWN**:
> *   **Lens** dislocation goes **DOWN**ward.
> *   **IQ** goes **DOWN** (Intellectual disability).
> *   **Bone density** goes **DOWN** (Osteoporosis).
> *(In Marfan syndrome, lens dislocation is UPward, IQ is normal, and bone density is normal).*

## Diagnosis
*   **Screening Tests:**
    *   **Urine nitroprusside test** (nitroprusside/cyanide test) is an effective screening tool. A positive reaction indicates excessive cystine or homocystine in the urine.
    *   Neonatal screening programs can detect the disorder early, before clinical manifestations appear.
*   **Biochemical Findings:**
    *   Markedly elevated plasma homocysteine levels (>100 Î¼mol/L; normal is <15 Î¼mol/L).
    *   High levels of plasma methionine (>50 Î¼mol/L).
    *   Increased urinary concentration of homocysteine.
*   **Confirmation:**
    *   Demonstration of deficient cystathionine beta-synthase enzyme activity.
    *   Molecular testing (DNA analysis) for variations in the *CBS* gene.

## Management
The primary therapeutic goal is to lower plasma homocysteine levels as close to normal as possible to prevent life-threatening vascular complications and ensure normal development. Treatment is most successful when initiated in the neonatal period.

### Dietary Therapy
*   **Methionine-restricted diet:** Lifelong restriction of dietary protein to limit methionine intake.
*   **Amino Acid Supplements:** Use of commercially available amino acid mixtures that lack methionine but are enriched with cystine supplements.
*   Frequent metabolic monitoring of total blood homocysteine levels is crucial to assess dietary control.

### Pharmacological Therapy
*   **[[Vitamin B6|Pyridoxine]] (Vitamin B6):** Administered as single-agent therapy in responsive patients at doses of 150-450 mg/day (e.g., 200 mg/day). A trial of B6 is standard to determine responsiveness.
*   **[[Folic Acid|Folic acid]]:** Oral supplementation (5 mg/day) is given to address associated folate deficiency.
*   **[[Vitamin B12]]:** Administered (1 mg IM once a month) for concurrent B12 deficiency.
*   **Betaine (Trimethylglycine):** Administered orally at 100 mg/kg/day (up to 250 mg/kg/day in divided doses). It is highly effective in lowering homocysteine levels and reducing vascular complications, particularly in patients with the classical non-pyridoxine responsive form.

### Surgical Considerations
If surgical intervention is required (e.g., surgical lens removal for subluxation/glaucoma), it must be performed under general anesthesia with extreme caution. These patients have a high risk of developing perioperative thromboembolism, making prophylactic measures and careful planning mandatory.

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
