---
status: pending
tags: []
subject: Obstetrics
topic: Special Topics In Obstetrics
up: 291
---

# Coagulation Disorders in Pregnancy

### Physiological Coagulation Changes in Pregnancy

Pregnancy is a naturally occurring hypercoagulable state designed to protect the mother from fatal hemorrhage during childbirth and the puerperium.

*   **Procoagulant Factors:** There is a marked increase in the production of coagulation factors. [[Fibrinogen]] (Factor I) levels rise significantly. [[Coagulation Cascade)|Factor II]], Factor VII, Factor VIII, Factor IX, Factor X, and Factor XII also show an increase.
*   **Anticoagulant Factors:** There is a relative decrease in natural anticoagulants like [[Protein S]] and a reduction in overall fibrinolytic activity.
*   **Routine Parameters:** Despite these changes, the bleeding time and clotting time generally remain within normal limits. 
*   **Platelets:** An increase in platelet consumption combined with maternal hemodilution can lead to a condition known as benign gestational thrombocytopenia.

> [!warning] Diagram Alert
> Flowchart illustrating the alterations in the coagulation cascade during normal pregnancy versus the non-pregnant state

---

### Inherited Thrombophilias

[[Coagulation Disorders in Pregnancy#Inherited Thrombophilias|Inherited thrombophilias]] are genetic conditions that predispose a pregnant woman to thrombosis and microvascular blockages, severely affecting obstetric outcomes due to the involvement of the placental vessels.

**Common Genetic Mutations and Deficiencies:**
1.  **Factor V Leiden mutation:** The most common inherited thrombophilia, characterized by resistance to activated protein C.
2.  **Prothrombin G20210A mutation:** Leads to elevated levels of prothrombin.
3.  **Protein C deficiency and Protein S deficiency:** Deficiencies in the body's natural anticoagulant system.
4.  **Antithrombin deficiency:** Highly thrombogenic, carrying a significant risk of [[venous thromboembolism]].
5.  **Hyperhomocysteinemia:** Often linked to MTHFR gene mutations.

**Obstetric Complications Associated with Inherited Thrombophilias:**
*   Recurrent pregnancy loss (habitual abortion)
*   Bad obstetric history (BOH)
*   Severe or early-onset [[preeclampsia]]
*   [[Fetal growth restriction]] (IUGR)
*   Placental abruption
*   [[Intrauterine fetal death]] (IUFD)

---

### Acquired Coagulation Disorders

#### Antiphospholipid Syndrome (APS)
An acquired autoimmune disorder characterized by the presence of specific autoantibodies that induce a prothrombotic state.

*   **Key Antibodies:** Lupus anticoagulant, anticardiolipin antibodies (IgG or IgM), and anti-beta-2 glycoprotein I antibodies.
*   **Pathogenesis:** These antibodies inhibit normal trophoblast function and cause thrombosis in the placental vascular bed, leading to uteroplacental insufficiency.
*   **Clinical Presentation:** Patients typically present with a history of recurrent fetal loss (especially late first-trimester or second-trimester), early-onset preeclampsia, and episodes of venous thrombosis or arterial thrombosis.
*   **Management:** Treatment heavily relies on prophylactic anticoagulation using low-dose aspirin combined with [[heparin]] (typically low-molecular-weight heparin) throughout pregnancy.

#### Disseminated Intravascular Coagulation (DIC) / Consumptive Coagulopathy
Disseminated intravascular coagulation is a catastrophic, life-threatening emergency in obstetrics characterized by widespread systemic activation of the coagulation cascade, leading to the consumption of [[platelets]] and [[clotting factors]], ultimately resulting in severe hemorrhage.

*   **Pathophysiology:** Triggered by the massive release of tissue thromboplastin into the maternal circulation.
*   **Obstetric Triggers:**
    *   Placental abruption (Abruptio placentae)
    *   Intrauterine fetal death (IUD) (especially if retained > 4 weeks)
    *   Severe preeclampsia / [[HELLP syndrome]]
    *   [[Amniotic fluid embolism]]
    *   [[Septic shock]] (often from infected abortions or chorioamnionitis)

**Diagnosis of DIC:**
Diagnosis is established via a coagulation profile assessment.
*   **Fibrinogen:** Decreased (Hypofibrinogenemia)
*   **Platelets:** Decreased (Thrombocytopenia)
*   **Fibrin Degradation Products (FDPs) / D-dimer:** Markedly elevated
*   **PT / aPTT:** Prolonged

**Management Principles of DIC:**
1.  **Treat the underlying cause:** The definitive arrest of the pathologic process requires the immediate delivery of the [[Human Chorionic Gonadotropin|fetus]] and the placenta.
2.  **Restore Hematologic Deficiency:** 
    *   Target fibrinogen level is > 150 mg/dL.
    *   **Fresh blood transfusion:** 1 unit (500 mL) of fresh blood contains 0.5 g of fibrinogen and raises the maternal fibrinogen level by 12.5 mg/dL. It also increases the platelet count by 10,000–15,000/cu mm, effectively replenishing the volume deficit.
    *   Use of [[Blood|fresh frozen plasma]] (FFP), cryoprecipitate, and platelet concentrates as guided by the specific hematological deficits.

---

### Thromboembolic Complications

Venous thromboembolism (VTE), encompassing [[deep vein thrombosis]] (DVT) and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]] (PE), is a leading cause of maternal mortality. Pregnancy amplifies VTE risk up to 6-fold.

**Pathophysiology (Virchow's Triad in Pregnancy):**
*Mnemonic to remember Virchow's Triad:* **SHE**
*   **S**tasis: Venous stasis due to the compression of the inferior vena cava and pelvic veins by the gravid uterus.
*   **H**ypercoagulability: Elevated procoagulant factors.
*   **E**ndothelial injury: Occurs during delivery or via surgical trauma (e.g., [[cesarean section]]).

**Pharmacotherapy for Coagulation Disorders in Pregnancy**

| Medication Class | Safety in Pregnancy | Indications & Comments |
| :--- | :--- | :--- |
| **Unfractionated Heparin (UFH)** | Safe (does not cross the placenta) | Used for rapid anticoagulation. Requires strict monitoring of aPTT levels. Can cause heparin-induced thrombocytopenia. |
| **Low-Molecular-Weight Heparin (LMWH)** | Safe (does not cross the placenta) | Drug of choice for prophylaxis and treatment (e.g., Enoxaparin). Easier dosing, less monitoring required, lower risk of [[osteoporosis]]. |
| **Warfarin (Coumadin)** | **Contraindicated** (crosses the placenta) | Causes warfarin embryopathy (chondrodysplasia punctata, bone stippling) if used in the first trimester. High risk of fetal hemorrhage and central nervous system anomalies. Used *only* safely in the postpartum period and does not contraindicate breastfeeding. |
| **Low-Dose Aspirin** | Safe | Used for prevention of preeclampsia and management of antiphospholipid syndrome. |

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
