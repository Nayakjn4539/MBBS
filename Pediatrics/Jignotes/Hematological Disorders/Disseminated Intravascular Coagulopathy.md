---
status: pending
tags: []
subject: Pediatrics
topic: Hematological Disorders
up: 302
---

# Disseminated Intravascular Coagulopathy

### Disseminated Intravascular Coagulopathy (DIC)

Disseminated intravascular coagulation (DIC) is a complex, acquired haemostatic defect occurring when there is *in vivo* activation of the coagulation mechanism. It results in an accelerated rate of conversion of [[fibrinogen]] to [[Coagulation Cascade)|fibrin]]. The inappropriate deposition of fibrin within [[blood vessels]] leads to the formation of disseminated microthrombi and a subsequent consumption coagulopathy.

#### Etiology
DIC is never a primary disease; it is always secondary to an underlying disease process that triggers systemic coagulation.

*   **Infectious Causes (Most Common):**
    *   Bacterial septicaemia (especially Gram-negative bacterial infections leading to [[septic shock]])
    *   [[Cutaneous Manifestations of Generalised disease#Meningococcal Septicaemia|Meningococcal septicaemia]] (often presenting with a fulminant course)
    *   Falciparum malaria
    *   Severe viral infections (predominantly in immunocompromised patients)
    *   Fungal infections (rarely)
*   **Non-Infectious Causes:**
    *   Haemolytic uraemic syndrome (HUS)
    *   Massive tissue trauma or [[burns]]
    *   Haemolytic transfusion reactions 
    *   Snake venoms
    *   Acute promyelocytic leukaemia
    *   Neonatal factors: Severe [[hypoxia]], [[acidosis]], prematurity, and vascular compromise

#### Pathogenesis
The primary trigger (e.g., endothelial damage, toxin release, or immune reaction) introduces procoagulant material (like tissue factor) into the circulation. This sets off a pathological cascade:
1.  Widespread activation of the coagulation cascade.
2.  Formation of microthrombi throughout the microcirculation.
3.  Depletion and consumption of [[platelets]] and [[clotting factors]] (especially fibrinogen, Factor V, and Factor VIII).
4.  Secondary activation of the fibrinolytic system, releasing fibrin degradation products (FDPs) which further inhibit normal clotting.
5.  Paradoxical combination of systemic [[thrombosis]] and severe bleeding tendency.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of disseminated intravascular coagulation from the initial trigger to widespread microthrombi formation consumption of factors and subsequent bleeding

#### Clinical Features
The clinical presentation of DIC is a combination of the underlying disease, bleeding, and microvascular thrombosis.

*   **Bleeding Manifestations:** In the majority of patients, bleeding is the most prominent clinical finding. 
    *   Petechiae, [[Hemorrhagic Disorders|purpura]], and ecchymoses
    *   Oozing from mucosal surfaces, venepuncture sites, and surgical wounds
    *   Gastrointestinal haemorrhage or subarachnoid haemorrhage
*   **Thrombotic Manifestations:** Less visibly obvious but highly destructive.
    *   Purpura fulminans: A severe complication characterized by peripheral [[gangrene]] of the fingers and toes due to microvascular occlusion (classically seen in meningococcal septicaemia).
    *   Oliguria indicating [[acute renal failure]]
    *   Hypoxia and pulmonary oedema
    *   Depression of consciousness signaling central nervous system infarction or [[shock]]

#### Laboratory Investigations
Diagnosis relies on a combination of clinical suspicion and a characteristic panel of hematological abnormalities.

| Parameter | Finding in DIC | Pathophysiological Reason |
| :--- | :--- | :--- |
| **Platelet count** | Low (Thrombocytopenia) | Consumption in widespread microthrombi |
| **Prothrombin time (PT)** | Prolonged | Consumption of extrinsic/common pathway clotting factors |
| **Activated partial thromboplastin time (aPTT)** | Prolonged | Consumption of intrinsic/common pathway clotting factors |
| **Thrombin time (TT)** | Prolonged | Low fibrinogen and interference by fibrin degradation products |
| **Fibrinogen** | Low | Accelerated conversion to fibrin |
| **Fibrin degradation products / D-dimers** | Elevated | Active [[fibrinolysis]] breaking down the formed clots |
| **Peripheral blood film** | Schistocytes (fragmented red cells) | Mechanical damage to red blood cells as they pass through fibrin meshes in the microvasculature |

*Mnemonic to remember DIC lab findings:*
**D.I.C.**
**D**ecreased: Platelets and Fibrinogen
**I**ncreased: Prothrombin time (PT), Activated partial thromboplastin time (aPTT), and D-dimers
**C**onsumption yielding fragmented cells (Schistocytes)

#### Differential Diagnosis in Bleeding Children/Neonates
It is crucial to differentiate DIC from other bleeding disorders by comparing the clinical state and basic coagulation screens.

| Condition | Clinical State | Platelets | PT | aPTT |
| :--- | :--- | :--- | :--- | :--- |
| **Disseminated Intravascular Coagulation** | Sick / Shock | Low | Prolonged | Prolonged |
| **Liver dysfunction** | Sick / Jaundiced | Normal (or low) | Prolonged | Prolonged |
| **Vitamin K deficiency bleeding (VKDB)** | Usually Well | Normal | Prolonged | Prolonged |
| **[[Immune thrombocytopenic purpura]] (ITP)** | Well | Low | Normal | Normal |

#### Management
The management of DIC is complex and must be tailored to the patient's exact clinical scenario.

1.  **Treat the Underlying Cause (Primary Objective):**
    *   DIC will not resolve until the triggering event is controlled. This includes aggressive antibiotic therapy for septicaemia, reversal of shock, or management of underlying malignancies.
2.  **Supportive and Replacement Therapy:**
    *   *Note:* Blood products should be given based on the clinical threat of bleeding, not merely to correct abnormal laboratory screens.
    *   **[[Blood|Fresh frozen plasma]] (FFP):** To replace depleted pro-coagulants.
    *   **Cryoprecipitate:** To specifically replace fibrinogen and Factor VIII.
    *   **Platelet transfusions:** For severe thrombocytopenia in actively bleeding patients.
3.  **Medical Interruption of the Consumptive Process:**
    *   **[[Anticoagulants]]:** The use of [[heparin]] (unfractionated or low-molecular-weight) is highly selective and generally reserved for cases where thrombotic processes dominate over bleeding (e.g., distinct deep vein thrombosis or severe purpura fulminans).
    *   **Protein-C concentrate:** Has been shown to be beneficial in patients with peripheral gangrene and Purpura fulminans.
4.  **Advanced Clearance Techniques:**
    *   **[[Neonatal Jaundice#Exchange Transfusion|Exchange transfusion]]:** May be utilized and is highly beneficial in the newborn period.
    *   **Plasma exchange:** Can be considered in older children for severe, refractory cases.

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
