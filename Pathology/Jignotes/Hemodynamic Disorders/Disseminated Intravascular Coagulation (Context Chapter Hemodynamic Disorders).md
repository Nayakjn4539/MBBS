---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 82
---

# Disseminated Intravascular Coagulation (Context Chapter Hemodynamic Disorders)

# Disseminated Intravascular Coagulation (DIC)

### Definition
Disseminated intravascular coagulation (DIC) is an acute, subacute, or chronic thrombohemorrhagic disorder characterized by the systemic activation of the coagulation system, leading to the widespread formation of fibrin thrombi in the microcirculation. This widespread clotting consumes [[platelets]] and coagulation factors (often termed **consumptive coagulopathy**), ultimately resulting in severe bleeding and hemorrhage. 

It is not a primary disease but rather a secondary complication of a wide variety of underlying disorders.

---

### Etiology and Associated Conditions
DIC develops as a secondary complication triggered by massive tissue damage, endothelial injury, or systemic infections. 

**Mnemonic:** **"DIC"** often humorously and grimly stands for **D**eath **I**s **C**oming, reflecting its catastrophic nature. To remember the major causes, remember **"O-INT"**:
*   **O**bstetric complications
*   **I**nfections
*   **N**eoplasms
*   **T**issue Injury 

* **Obstetric complications (Most common):** [[Abruptio Placentae|Abruptio placenta]], [[septic abortion]], [[intrauterine fetal death]], chorioamnionitis, [[amniotic fluid embolism]], severe [[eclampsia]], degenerated [[hydatidiform mole]], and fetomaternal blood passage.
* **Infections:** Gram-negative sepsis (due to endotoxins), [[meningococcemia]] (associated with [[Waterhouse-Friderichsen syndrome]]), [[histoplasmosis]], and severe [[malaria]] (especially *Plasmodium falciparum*).
* **Neoplasms:** [[Adenocarcinoma]] (especially [[carcinoma of pancreas]], prostate, lung, and stomach) and Acute promyelocytic leukemia (AML-M3).
* **Massive Tissue Injury:** Extensive trauma, severe [[burns]], and extensive surgery.
* **Miscellaneous:** Liver disease, [[shock]], [[snake bite]], heat stroke, acute [[Pre-Hepatic Jaundice|intravascular hemolysis]] (e.g., hemolytic transfusion reactions), and giant [[hemangioma]] (Kasabach-Merritt syndrome).

---

### Pathogenesis

The pathogenesis of DIC involves a complex and dynamic interplay between thrombosis and bleeding.

> [!warning] Diagram Alert
> Flowchart showing the dual pathways of DIC pathogenesis leading to simultaneous ischemia and hemorrhage

#### 1. Initiation of Thrombosis (Clotting Phase)
*   **Trigger Mechanism:** The process is initiated by massive release of tissue factor (thromboplastin) or widespread endothelial injury and activation.
*   **Widespread Microthrombi:** This leads to systemic activation of [[Direct Thrombin Inhibitors|thrombin]] and the deposition of fibrin-rich thrombi within the small vessels (capillaries and arterioles) throughout the body.
*   **Consequence:** Vascular occlusion compromises tissue perfusion, leading to widespread tissue hypoxia, [[Acute Limb ischemia|ischemia]], and [[infarction]] (commonly affecting the brain, heart, kidneys, adrenals, and gastrointestinal tract).

#### 2. Consumptive Coagulopathy and Fibrinolysis (Bleeding Phase)
*   **Depletion of Resources:** The extensive formation of microthrombi rapidly consumes and depletes circulating platelets and coagulation factors (such as Factor V, [[Coagulation Cascade)|Factor VIII]], and [[fibrinogen]]).
*   **Secondary Fibrinolysis:** The presence of widespread fibrin stimulates the fibrinolytic system. Plasminogen is converted to Fibrinolytics, which actively cleaves both fibrin and serum fibrinogen.
*   **Generation of FDPs:** The breakdown of fibrin/fibrinogen generates fibrin degradation products (FDPs) and D-dimer. FDPs possess strong anticoagulant properties and further inhibit platelet aggregation and fibrin formation.
*   **Consequence:** The combination of depleted clotting factors, severe [[Drug Induced Thrombocytopenia|thrombocytopenia]], and the anticoagulant effect of FDPs leads to uncontrollable hemorrhage.

---

### Clinical Features

The clinical presentation of DIC spans a spectrum from ischemic manifestations to catastrophic bleeding:
*   **Bleeding Diathesis:** Spontaneous bleeding from mucosal surfaces, venipuncture sites, and surgical wounds. Manifests as petechiae, [[Hemorrhagic Disorders|purpura]], ecchymoses, [[hematuria]], and gastrointestinal bleeding.
*   **Microvascular Thrombosis:** Can cause [[acute renal failure]], [[Hemodynamic Pulmonary Edema|pulmonary edema]]/[[acute respiratory distress syndrome]] (ARDS) ("shock lung"), central nervous system disturbances (delirium, coma), and [[adrenal insufficiency]].
*   **Microangiopathic Hemolytic Anemia (MAHA):** As red blood cells are forced through the narrowed, fibrin-meshed microvasculature, they are mechanically fragmented.

---

### Laboratory Diagnosis

Diagnosis is established through a combination of a complete blood count, peripheral smear, and a full coagulation profile. In DIC, *all* major screening tests for hemostasis are abnormal.

#### 1. Peripheral Blood Smear
*   **Red Blood Cells:** Demonstrates features of microangiopathic hemolytic anemia. The hallmark is the presence of fragmented red cells called **schistocytes** (also appearing as "helmet cells", "burr cells", or "triangular cells").
*   **Platelets:** Marked reduction in number (thrombocytopenia). 

#### 2. Coagulation Profile
| Laboratory Test | Finding in DIC | Underlying Mechanism |
| :--- | :--- | :--- |
| **Platelet count** | **Decreased** (< 100,000/μL) | Massive consumption in microthrombi |
| **Bleeding time (BT)** | **Prolonged** | Due to severe thrombocytopenia |
| **Prothrombin time (PT)** | **Prolonged** | Consumption of extrinsic/common pathway factors |
| **Activated partial thromboplastin time (APTT)** | **Prolonged** | Consumption of intrinsic/common pathway factors |
| **Thrombin time (TT)** | **Prolonged** | Fibrinogen depletion and inhibition by FDPs |
| **Fibrinogen level** | **Decreased** | Consumed during widespread clot formation |
| **Fibrin degradation products (FDPs) / D-dimer** | **Markedly Increased / Positive** | Rapid breakdown of cross-linked fibrin by plasmin |

*Note: The highly elevated levels of D-dimer (a specific type of cross-linked fibrin degradation product) strongly confirm the presence of active [[fibrinolysis]] subsequent to [[thrombosis]], distinguishing DIC from other primary bleeding disorders.*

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
