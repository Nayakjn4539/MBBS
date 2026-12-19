---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 79
---

# Antiphospholipid Antibody Syndrome

### Antiphospholipid Antibody Syndrome (APS)

**Definition**
Antiphospholipid Antibody Syndrome (APS) is a clinical disorder characterized by the triad of recurrent vascular thrombosis (venous or arterial), pregnancy-related morbidities (recurrent miscarriages), and the presence of circulating autoantibodies directed against anionic membrane phospholipids or their associated plasma proteins. It is a major acquired cause of a hypercoagulable state (thrombophilia).

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Antiphospholipid Antibody Syndrome: showing autoantibodies binding to target proteins on endothelial cells and platelets, leading to complement activation, cellular activation, and subsequent thrombus formation.

---

### Etiopathogenesis

The exact trigger for autoantibody production is often unknown, but the mechanism of [[thrombosis]] involves a complex interaction between antibodies, cellular components, and the coagulation cascade.

*   **Target Antigens:** The antibodies do not target the phospholipids directly but rather the plasma proteins bound to them. The most important antigenic targets include:
    *   **β2-glycoprotein I**: A plasma protein with strong avidity for phospholipids expressed on the surfaces of [[Mechanisms maintining Fluidity of Blood|endothelial cells]], [[monocytes]], [[platelets]], and trophoblasts.
    *   **[[Cardiolipin]]**: A phospholipid antigen primarily found in the inner mitochondrial membrane.
*   **Mechanism of Thrombosis:**
    *   **Cellular Activation:** Anti-β2-glycoprotein antibodies bind and activate endothelial cells, monocytes, and platelets, shifting the vascular environment toward a prothrombotic state. 
    *   **Coagulation Cascade Alteration:** There is evidence of complement activation and the inhibition of normal [[fibrinolysis]].
    *   **Pregnancy Morbidity:** Antibodies target trophoblasts, leading to defective placentation, placental microthrombosis, and subsequent fetal loss.

---

### Classification

APS can occur independently or in conjunction with an underlying systemic autoimmune disease. 

| Type of APS | Key Characteristics |
| :--- | :--- |
| **Primary Antiphospholipid Syndrome** | Occurs in the *absence* of any underlying autoimmune disease. Patients only exhibit features of APS. |
| **Secondary Antiphospholipid Syndrome** | Occurs in association with an underlying autoimmune disorder, most classically **[[Systemic Lupus Erythematosus]] (SLE)**. |

---

### Clinical Manifestations

The clinical presentation depends heavily on the vascular bed involved. It uniquely causes both venous and arterial thrombi. 

*   **Venous Thrombosis:** 
    *   [[Deep vein thrombosis]] (DVT) of the lower extremities is the most common presentation.
    *   Can embolize, leading to [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]] and subsequently [[pulmonary hypertension]] (from recurrent subclinical emboli).
*   **Arterial Thrombosis:**
    *   Cerebral vasculature involvement leading to [[Stroke and Rheumatic Heart Disease|stroke]] or transient ischemic attacks (TIAs).
    *   Bowel infarction due to mesenteric artery thrombosis.
    *   Renovascular hypertension due to renal artery involvement.
*   **Obstetric Complications:**
    *   Recurrent spontaneous miscarriages, typically in the second or third trimester.
    *   Premature birth due to severe preeclampsia or placental insufficiency.
*   **Cardiac Manifestations:**
    *   [[Valvular heart disease]]: Non-bacterial sterile vegetations on heart valves, classically known as **Libman-Sacks endocarditis** (frequently seen in secondary APS with SLE).
*   **Dermatological/Hematological:**
    *   [[Livedo reticularis]] (a purplish, lace-like skin discoloration).
    *   Thrombocytopenia (due to antibody-mediated platelet consumption).

---

### Laboratory Diagnosis

The diagnosis requires the correlation of clinical criteria (thrombosis or pregnancy morbidity) with specific laboratory findings.

**1. Autoantibody Testing:**
*   **Anti-cardiolipin antibodies**: IgG or IgM isotypes detected in serum.
*   **Anti-β2-glycoprotein I antibodies**: IgG or IgM isotypes.
*   **Lupus anticoagulant**: Detected via functional coagulation assays.

**2. The aPTT Paradox (In-Vitro vs. In-Vivo):**
*   *In-vitro (in the test tube):* Lupus anticoagulant binds to the phospholipids used in the laboratory assay, thereby *prolonging* the activated partial thromboplastin time (aPTT).
*   *In-vivo (in the patient):* The antibodies promote cellular activation and coagulation, leading to a high risk of *thrombosis*.

**3. False-Positive Syphilis Serology:**
*   Patients with APS often show a false-positive [[Syphilis|VDRL test]] or RPR test. This occurs because the reagent used in these syphilis screening tests contains cardiolipin, which cross-reacts with the patient's anti-cardiolipin antibodies.

---

### 🧠 Mnemonic for APS Manifestations & Diagnosis

Remember **"CLOT"** for the major features of Antiphospholipid Syndrome:
*   **C** - **C**oagulation defect (Prolonged aPTT) & **C**ardiolipin antibodies
*   **L** - **L**ivedo reticularis & **L**upus anticoagulant
*   **O** - **O**bstetric morbidities (Recurrent miscarriages)
*   **T** - **T**hrombosis (Arterial and Venous) & **T**hrombocytopenia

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
