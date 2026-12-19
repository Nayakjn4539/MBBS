---
status: pending
tags: []
subject: Physiology
topic: Blood Coagulation
up: 476
---

# Abnormalities of Coagulation

### Hemophilia

Hemophilia is a prominent hemorrhagic disease caused by the selective deficiency of specific [[clotting factors]]. The most relatively common variant is [[Hemophilia A]], which is directly caused by a deficiency in factor VIII. 

**Clinical Features**
*   Patients often present with spontaneous hemorrhage.
*   Bleeding can occur spontaneously directly into tissues and various body cavities.

**Diagnostic Findings**
*   **Activated Partial Thromboplastin Time (APTT):** Prolonged, reflecting the defect in the intrinsic coagulation pathway.
*   **[[Abnormalities of Coagulation|Prothrombin Time]] (PT):** Normal.
*   **Bleeding Time:** Normal, indicating intact primary plug formation by [[platelets]].
*   **Confirmatory Test:** A functional assay of factor VIII coagulant activity in the plasma is the definitive diagnostic tool.

**Management and Treatment**
*   The cornerstone of therapy aims to raise factor VIII to a hemostatic level. 
*   This can be achieved via the transfusion of fresh blood or specific plasma products, including factor VIII-concentrate, fresh-frozen plasma, and cryoprecipitate.
*   *Contraindications:* Patients must strictly avoid [[aspirin]], NSAIDs (NSAIDs), and other medications that interfere with platelet aggregation to prevent exacerbating the bleeding tendency.

> [!warning] Diagram Alert
> flowchart showing the intrinsic and extrinsic coagulation pathways highlighting the specific factor deficit in hemophilia

---

### von Willebrand Disease

von Willebrand Disease is a bleeding disorder caused by a deficiency or dysfunction of the von Willebrand factor. 

**Pathophysiology**
*   The deficiency directly reduces platelet adhesion to damaged vascular surfaces.
*   Because von Willebrand factor normally stabilizes and carries factor VIII in the circulation, its deficiency simultaneously results in lowered plasma factor VIII levels.
*   The condition manifests as either a congenital or acquired disease. 
*   In specific acquired settings, the large von Willebrand molecule is subject to cleavage and subsequent inactivation by the plasma metalloprotease ADAM-13. This cleavage typically occurs in vascular regions where fluid shear stress is elevated.

**Management and Treatment**
*   Select patients can be treated with [[desmopressin]]. 
*   Desmopressin stimulates the endogenous production and release of factor VIII, making it an effective prophylactic treatment particularly prior to dental procedures or general surgery.

> **Mnemonic for von Willebrand Disease (vWD):**
> Think of **vWF** as the body's **V**elcro **W**ith **F**actor 8!
> *   **V**elcro: It sticks platelets to the endothelium (platelet adhesion).
> *   **W**ith **F**actor 8: It binds and protects Factor VIII in the blood. 

---

### Disseminated Intravascular Coagulation (DIC)

Disseminated Intravascular Coagulation (DIC) is an extreme systemic complication of blood coagulation representing a severe breakdown of normal hemostatic balance.

**Pathophysiology and Diagnosis**
*   DIC operates as a profound state of consumptive coagulopathy. 
*   Widespread, uncontrolled clotting simultaneously depletes the body's clotting factors and triggers counter-regulatory [[fibrinolysis]].
*   **Diagnostic Marker:** The excessive fibrinolysis initiated by Fibrinolytics causes a marked increase in the levels of fibrin degradation products (FDP). Elevated FDP levels detected in the [[blood]] and urine are highly diagnostic of DIC. 

> [!warning] Diagram Alert
> illustration demonstrating the cycle of widespread clotting factor consumption and simultaneous fibrinolysis seen in disseminated intravascular coagulation

---

### Summary of Bleeding Disorder Characteristics

| Disease | Primary Defect | Key Laboratory/Diagnostic Findings | Primary Treatment |
| :--- | :--- | :--- | :--- |
| **Hemophilia A** | Factor VIII deficiency | Prolonged APTT; Normal PT; Normal Bleeding Time; Low Factor VIII assay | Factor VIII-concentrate, cryoprecipitate, fresh-frozen plasma |
| **von Willebrand Disease** | von Willebrand factor deficiency | Reduced platelet adhesion; Lowered plasma factor VIII | Desmopressin (especially pre-surgery) |
| **Disseminated Intravascular Coagulation** | Consumptive coagulopathy | Elevated fibrin degradation products (FDP) in blood and urine | Target underlying cause; supportive care for coagulopathy |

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
