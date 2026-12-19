---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 511
---
# Disseminated Intravascular Coagulation (DIC)

Disseminated intravascular coagulation (DIC) is an acute, subacute, or chronic thrombohemorrhagic disorder characterized by the excessive and systemic activation of the coagulation cascade. It is not a primary disease but a secondary complication of a wide variety of underlying disorders. The hallmark of DIC is the paradoxical combination of widespread microvascular thrombosis and profound bleeding diathesis.

### Aetiology and Associated Conditions
DIC is triggered by conditions that release procoagulant substances into the blood or cause widespread endothelial injury. 

**Mnemonic to remember the major causes of DIC:** **"DIC"**
*   **D** – **Delivery** (Obstetric complications)
*   **I** – **Infections** (Sepsis)
*   **C** – **Cancer/Carcinoma** (Neoplastic conditions)

#### 1. Obstetric Complications
These are the most common causes of acute DIC due to the release of tissue thromboplastin from the placenta or amniotic fluid into the maternal circulation.
*   [[Abruptio placentae]]
*   [[Septic abortion]]
*   Retained dead fetus (Intrauterine death)
*   [[Amniotic fluid embolism]]
*   Severe [[eclampsia]]

#### 2. Infections (Sepsis)
*   Gram-negative sepsis (release of [[Mechanisms of Bacterial Injury#Endotoxins|endotoxins]] / lipopolysaccharides)
*   Gram-positive infections
*   [[Meningococcemia]] (frequently leading to [[Waterhouse-Friderichsen syndrome]])
*   Severe malaria (especially *[[Malaria|Plasmodium falciparum]]*)
*   Fungal infections (e.g., [[histoplasmosis]])

#### 3. Neoplastic Disorders
*   Acute promyelocytic leukemia (AML-M3) – release of procoagulants from neoplastic promyelocytes.
*   Mucin-secreting adenocarcinomas (e.g., carcinomas of the pancreas, prostate, lung, and stomach).

#### 4. Massive Tissue Injury
*   Severe trauma or extensive surgery
*   Extensive burns
*   Heat stroke

#### 5. Miscellaneous Causes
*   [[Acute liver failure]]
*   Snake bites (venom often contains potent coagulation activators)
*   Incompatible [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] (causing massive hemolysis)
*   [[Shock]] and severe [[hypoxia]]

---

### Pathogenesis

The pathophysiology of DIC is a complex interplay between clot formation and clot dissolution. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of DIC starting from endothelial injury/tissue factor release, splitting into the coagulation cascade (microthrombi, consumption of factors) and fibrinolysis activation (FDPs, bleeding)

1. **Initiation of Thrombosis:** 
   *   Massive release of tissue factor (Factor III) or widespread endothelial damage initiates the extrinsic and intrinsic pathways of the coagulation cascade.
   *   This leads to the systemic generation of [[Direct Thrombin Inhibitors|thrombin]].
2. **Microvascular Thrombosis:** 
   *   Excessive thrombin converts [[fibrinogen]] into [[Coagulation Cascade)|fibrin]], leading to widespread deposition of fibrin microthrombi in the capillaries and arterioles (especially in the kidneys, brain, lungs, and heart).
   *   Consequence: Tissue hypoxia, [[Acute Limb ischemia|ischemia]], and organ dysfunction.
3. **Consumption Coagulopathy:** 
   *   The rampant formation of microthrombi rapidly depletes [[platelets]] and coagulation factors (especially Factors V, VIII, prothrombin, and fibrinogen).
   *   Consequence: A severe bleeding tendency.
4. **Secondary Fibrinolysis:** 
   *   The widespread thrombosis activates the fibrinolytic system, converting plasminogen to Fibrinolytics.
   *   Plasmin degrades both fibrin and fibrinogen, generating fibrin degradation products (FDPs), including D-dimer.
   *   FDPs possess potent anticoagulant properties and inhibit platelet aggregation, further exacerbating the hemorrhagic state.

---

### Clinical Features

The clinical presentation of DIC exists on a spectrum from predominantly thrombotic to predominantly hemorrhagic, depending on the speed of onset and underlying cause.

*   **Hemorrhagic Manifestations (Most common in acute DIC):**
    *   Spontaneous bruising, petechiae, [[Hemorrhagic Disorders|purpura]], and ecchymoses.
    *   Oozing of blood from venipuncture sites, surgical wounds, and mucosal surfaces.
    *   Severe internal hemorrhage (e.g., intracranial, gastrointestinal).
*   **Thrombotic Manifestations (Organ Failure):**
    *   Kidneys: [[Acute renal failure]] (oliguria, hematuria) due to microinfarcts.
    *   Lungs: Dyspnea, cyanosis, and [[acute respiratory distress syndrome]] (ARDS) or "shock lung".
    *   Brain: Neurological deficits, convulsions, or coma.
    *   Adrenals: Bilateral adrenal hemorrhage (Waterhouse-Friderichsen syndrome).
*   **Hematological Manifestations:**
    *   Microangiopathic hemolytic anemia (MAHA): As red blood cells are forced through the narrowed, fibrin-meshed microvasculature, they are physically sheared and fragmented.

---

### Laboratory Diagnosis

The diagnosis of DIC relies on a combination of clinical suspicion and a characteristic profile of hematological abnormalities.

| Parameter | Laboratory Finding | Pathophysiological Reason |
| :--- | :--- | :--- |
| **Platelet Count** | Markedly decreased (< 100,000/µL) | Widespread consumption in microthrombi formation. |
| **Prothrombin Time (PT)** | Prolonged (> 15 seconds) | Consumption and depletion of extrinsic pathway factors (especially Factor VII, V, X, Prothrombin, Fibrinogen). |
| **Activated Partial Thromboplastin Time (aPTT)** | Prolonged | Consumption and depletion of intrinsic pathway factors. |
| **Thrombin Time (TT)** | Prolonged | Hypofibrinogenemia and interference by FDPs. |
| **Plasma Fibrinogen** | Markedly decreased | Consumed to form fibrin clots; degraded by plasmin. |
| **Fibrin Degradation Products (FDPs)** | Markedly elevated | Breakdown of fibrin and fibrinogen by overactive plasmin. |
| **D-dimer** | **Markedly elevated (Highly specific)** | Specific product of cross-linked fibrin breakdown, confirming active coagulation and secondary fibrinolysis. |

#### Peripheral Blood Smear Examination
*   **Red Blood Cell Morphology:** Characterized by microangiopathic hemolytic anemia features. The smear shows abundant fragmented red cells, classically referred to as schistocytes, **helmet cells**, and **burr cells**.
*   **Platelet Morphology:** True [[Drug Induced Thrombocytopenia|thrombocytopenia]] with an absence of platelet clumps. Large, immature platelets may be seen as the bone marrow attempts to compensate.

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
