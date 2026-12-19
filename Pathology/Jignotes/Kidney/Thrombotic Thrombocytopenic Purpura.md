---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 715
---
# Thrombotic Thrombocytopenic Purpura (TTP)

**Thrombotic thrombocytopenic purpura** (TTP) is a rare, life-threatening hematological disorder characterized by the widespread formation of platelet-rich **microthrombi** in the microcirculation (arterioles, capillaries, and venules) throughout the body. It belongs to the spectrum of **microangiopathic hemolytic anemia** (MAHA).

### Aetiopathogenesis
The central pathophysiological defect in TTP lies in the uncontrolled activation and aggregation of platelets due to an enzyme deficiency. 
*   **Enzyme Defect**: TTP is caused by a deficiency or mutation of the **ADAMTS-13** gene/enzyme (a zinc-containing metalloproteinase).
*   **Mechanism**:
    1. Normally, **ADAMTS-13** cleaves ultra-large **[[Platelets|von Willebrand factor]]** (vWF) multimers into smaller, less adhesive fragments.
    2. Due to the lack of **ADAMTS-13**, these ultra-large **vWF multimers** accumulate in the plasma.
    3. The uncleaved ultra-large multimers are highly prothrombotic and spontaneously bind to **platelet receptors** (such as **Glycoprotein Ib/IX**).
    4. This leads to massive, widespread **platelet aggregation** and the formation of hyaline **microthrombi** in the small blood vessels.
    5. As red blood cells pass through these partially occluded microvessels, they are subjected to high shear stress and are mechanically fragmented, producing **schistocytes**.

> [!warning] Diagram Alert
> Pathogenesis of TTP showing deficiency of ADAMTS-13 enzyme leading to uncleaved ultra-large vWF multimers, subsequent platelet trapping, and mechanical fragmentation of passing RBCs

### Clinical Features
The clinical presentation of TTP is classically described by a diagnostic pentad. 
*Mnemonic to remember the Clinical Pentad of TTP: **FAT RN***
*   **F**ever
*   **A**naemia (**Microangiopathic hemolytic anemia**)
*   **T**hrombocytopenia (presents with **petechiae**, **[[Hemorrhagic Disorders|purpura]]**, or mucosal bleeding)
*   **R**enal abnormalities (usually mild, such as hematuria or mild azotemia; severe renal failure is more characteristic of **[[Hemolytic uremic syndrome]]**)
*   **N**eurological deficits (transient and fluctuating, ranging from headache and confusion to seizures, hemiparesis, and coma. *Neurological symptoms are the most common and prominent feature of TTP.*)

*Note: While the pentad is classic, a patient does not need to have all 5 features to be diagnosed and treated for TTP. The presence of MAHA and thrombocytopenia alone is sufficient to suspect TTP.*

### Laboratory Findings
Laboratory investigations are aimed at confirming the presence of hemolysis, platelet consumption, and differentiating TTP from other similar conditions like **Disseminated intravascular coagulation** (DIC).
#### 1. Hematological Profile
*   **Complete Blood Count (CBC)**:
    *   Marked decrease in **platelet count** (Thrombocytopenia).
    *   Decreased **[[hemoglobin]]** (Anaemia).
    *   Leukocytosis (sometimes presenting as a **leukaemoid reaction**).
*   **Peripheral Blood Smear (PBS)**:
    *   Presence of numerous **schistocytes** (fragmented red cells, helmet cells, burr cells, or triangular cells) due to mechanical destruction.
    *   Polychromasia and increased **[[Red Cells|reticulocyte count]]** (compensatory erythroid hyperplasia).

#### 2. Biochemical Markers of Hemolysis
*   Elevated serum **[[lactate dehydrogenase]]** (LDH).
*   Elevated unconjugated (indirect) **[[bilirubin]]**.
*   Decreased serum **haptoglobin**.
*   **Haemoglobinuria** and **haemosiderinuria** may be present (signs of intravascular hemolysis).

#### 3. Coagulation Profile
*Crucial for differentiating TTP from DIC:*
*   **Prothrombin time** (PT): **Normal**
*   **Activated partial thromboplastin time** (aPTT): **Normal**
*   *Interpretation*: Unlike DIC, where the coagulation cascade is massively activated and clotting factors are consumed (prolonging PT/aPTT), TTP is strictly a primary platelet aggregation disorder. 

#### 4. Specialized Tests
*   **Coombs test** (Direct Antiglobulin Test): **Negative** (Rules out **[[Auto-immune hemolytic anemia|Autoimmune hemolytic anemia]]**).
*   **ADAMTS-13 assay**: Markedly decreased activity (<10%) confirms the diagnosis.

### Histopathology and Biopsy Findings
A tissue biopsy is rarely needed for diagnosis today due to advanced blood assays, but if performed (e.g., from the gingiva, skin, or bone marrow):
*   **Bone Marrow**: Shows normal or slightly increased **megakaryocytes** (compensatory to peripheral consumption) accompanied by myeloid hyperplasia.
*   **Vessel Pathology**: Demonstrates typical hyaline **microthrombi** plugging the **arterioles**, **capillaries**, and **venules**.
*   *Key Feature*: These microthrombi are unassociated with any inflammatory changes in the vessel wall (i.e., true **[[vasculitis]]** is strictly absent).

### Differential Diagnosis Table: TTP vs. DIC vs. HUS

| Feature | **Thrombotic thrombocytopenic purpura** (TTP) | **Hemolytic uremic syndrome** (HUS) | **Disseminated intravascular coagulation** (DIC) |
| :--- | :--- | :--- | :--- |
| **Primary Defect** | **ADAMTS-13** deficiency | Endothelial damage (often by E. coli O157:H7 Shiga-like toxin) | Activation of the coagulation cascade |
| **Major Organ Involved** | Brain / Central Nervous System | Kidneys | Systemic (Multiple organs) |
| **Platelet Count** | Decreased | Decreased | Decreased |
| **PT / aPTT** | Normal | Normal | **Prolonged** |
| **Schistocytes** | Present (+++) | Present (++) | Present (+) |
| **Fibrin Degradation Products (FDPs) / D-dimer** | Normal | Normal | **Elevated** |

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
