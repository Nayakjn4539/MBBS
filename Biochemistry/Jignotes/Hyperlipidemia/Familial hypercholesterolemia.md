---
status: pending
tags: []
subject: Biochemistry
topic: Hyperlipidemia
up: 422
---

# Familial hypercholesterolemia

### Familial Hypercholesterolemia (Type IIa Hyperlipoproteinemia)

**Familial hypercholesterolemia** (FH), classified as **Type IIa** in the Fredrickson classification of hyperlipoproteinemias, is a primary genetic dyslipidemia. It is characterized by severely elevated levels of [[Low Density Lipoprotein|Low density lipoproteins]] (LDL) and [[cholesterol]] in the blood, predisposing patients to early-onset [[Cardiovascular Diseases\|cardiovascular disease]].

#### Genetics and Inheritance
Familial hypercholesterolemia follows an **[[autosomal dominant]]** pattern of inheritance. It occurs in two forms based on zygosity:

*   **Heterozygous familial hypercholesterolemia**:
    *   Incidence: Approximately 1 in 500 persons (relatively common).
    *   Presentation: Symptoms typically appear in the third or fourth decade of life.
    *   Lipid Levels: Plasma cholesterol levels range from 250 to 500 mg/dL.
*   **Homozygous familial hypercholesterolemia**:
    *   Incidence: Extremely rare (1 in 1 million).
    *   Presentation: Severe, early-onset presentation. Patients rarely survive the second decade of life without aggressive intervention due to severe [[ischemic heart disease]] or [[Myocardial Infarction)|myocardial infarction]].
    *   Lipid Levels: Total cholesterol can exceed 600 mg/dL, and [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] can range from 200 to 400 mg/dL in young children.

#### Biochemical Defect and Pathophysiology
The fundamental defect in Type IIa is the deficiency or malfunction of the **[[High Density Lipoprotein\|LDL receptor]]** on the surface of hepatic and peripheral cells. Normally, the LDL receptor binds to [[Apolipoproteins|Apolipoprotein B-100]] (Apo B-100) on the LDL particle, internalizing it for degradation.

Mutations causing the defect can occur in several ways:
1.  **Receptor Deficiency**: Complete absence of LDL receptors on the cell surface.
2.  **Defective Binding**: The receptor is present, but a mutation (e.g., substitution of glutamine for arginine at the 3500th amino acid, known as familial defective apo B) leads to poor binding of Apolipoprotein B-100 to the receptor.
3.  **Internalization Defect**: The receptor binds LDL properly, but the receptor-LDL complex is not internalized (endocytosed) into the cell.

**Metabolic Consequence**: 
Because LDL is not cleared from the blood, cellular cholesterol levels drop. The lack of intracellular cholesterol fails to trigger the normal feedback inhibition of **[[HMG-CoA reductase]]** (the rate-limiting enzyme of cholesterol biosynthesis). Consequently, endogenous [[cholesterol synthesis]] continues unchecked, vastly exacerbating the [[hypercholesterolemia]].

> [!warning] Diagram Alert
> normal versus defective low density lipoprotein receptor pathway

#### Lipid Profile and Laboratory Findings
Patients with Type IIa hyperlipoproteinemia exhibit a highly characteristic lipid profile.

| Parameter | Finding in Type IIa |
| :--- | :--- |
| **Total cholesterol** | Markedly Increased (â†‘â†‘) |
| **LDL cholesterol** | Markedly Increased (â†‘â†‘) |
| **[[Triglycerides]] (TAG)** | Normal (N) |
| **Very low density lipoproteins (VLDL)** | Normal (N) |
| **High density lipoproteins (HDL)** | Normal or slightly decreased |
| **Plasma Appearance (after 24 hrs)** | Clear (no milky layer, as triglycerides are normal) |

#### Clinical Features
The chronic elevation of LDL cholesterol results in the abnormal deposition of cholesterol in various tissues, particularly the arteries and skin.

*   **Premature atherosclerosis**: Severe and early plaque formation leading to coronary artery disease (CAD), myocardial infarction, and cerebrovascular accidents.
*   **Tendon xanthomas**: Nodular lipid deposits typically found over tendons, mostly notably the Achilles tendon and the extensor tendons of the hands.
*   **Tuberous xanthomas**: Yellow plaques containing cholesterol over the elbows and knees.
*   **[[High Density Lipoprotein|Xanthelasma]]**: Yellowish lipid deposits found under the periorbital skin (eyelids).
*   **[[Corneal arcus]]**: A white or grey opaque ring in the corneal margin due to cholesterol deposition.
*   **Absence of Pancreatitis**: Unlike hypertriglyceridemic states (e.g., Type I or V), [[Acute Pancreatitis|pancreatitis]] is *not* a feature of Type IIa.

> **Mnemonic for Type IIa Hyperlipidemia:**
> **"IIa is AWFUL"**
> **A** - [[Atherosclerosis]] (premature)
> **W** - White clear plasma (normal triglycerides)
> **F** - Familial hypercholesterolemia (Autosomal Dominant)
> **U** - Up LDL cholesterol
> **L** - LDL receptor defect 

#### Management and Treatment
Treatment requires a multi-pronged approach to lower LDL cholesterol and reduce cardiovascular risk.

**1. Lifestyle and Dietary Modifications:**
*   Strict low-cholesterol diet.
*   Decreased intake of [[saturated fatty acids]] and substitution with [[Lipid Chemistry|polyunsaturated fatty acids]] (PUFA).
*   Weight loss and regular exercise.

**2. Pharmacological Therapy:**
*   **[[HMG-CoA Reductase Inhibitors|Statins]]** (e.g., [[Atorvastatin]], [[Simvastatin]]): First-line drugs. They inhibit HMG-CoA reductase, decreasing endogenous cholesterol synthesis and upregulating hepatic LDL receptors.
*   **[[Bile acid sequestrants]]** (e.g., [[Cholestyramine]], [[Colestipol]]): Bind bile acids in the gut, preventing reabsorption and forcing the liver to use up cholesterol to synthesize more bile acids.
*   **Cholesterol Absorption Inhibitors** (e.g., [[Ezetimibe]]): Inhibits intestinal cholesterol absorption via the Niemann-Pick C-like 1 protein.
*   **[[Vitamin B3|Niacin]] (Nicotinic acid)**: Can be used as an adjunct to lower LDL and raise HDL.

**3. Advanced Therapies (for Homozygous FH / Severe Cases):**
*   **LDL apheresis**: Extracorporeal removal of LDL from the blood, similar to dialysis.
*   **Lomitapide**: A small molecule inhibitor of microsomal triglyceride transfer protein (MTP).
*   **Mipomersen**: An antisense oligonucleotide directed against Apolipoprotein B-100.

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
