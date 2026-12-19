---
status: pending
tags: []
subject: Obstetrics
topic: Pharmacotherapeutics In Obstetrics
up: 245
---

# Anticoagulants in Obstetrics

Anticoagulants are not routinely prescribed during pregnancy, but they become critical in managing specific high-risk conditions. The management of these medications requires careful balancing of maternal and fetal risks, particularly concerning teratogenicity and peripartum hemorrhage.

### Indications for Anticoagulation
The primary indications for anticoagulant use during pregnancy and the puerperium include:
*   Cardiac disease (e.g., women with [[Types of Porsthetic valves for heart#Prosthetic Heart Valves|prosthetic heart valves]])
*   [[Venous thromboembolism]] (VTE), including [[deep vein thrombosis]] and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]]
*   Antiphospholipid syndrome

---

## Unfractionated Heparin (UFH)
UFH is often considered for the initial treatment of thromboembolism and in clinical situations where delivery, surgery, or thrombolysis may be imminent due to its shorter half-life and reversibility.

*   **Intravenous Therapy:** Initiated with a bolus IV dose of 70 to 100 U/kg (approximately 5000 to 10,000 U), followed by a continuous IV infusion starting at 1000 U/hr or 15 to 20 U/kg/hr.
*   **Monitoring:** The dose is titrated to achieve an activated partial thromboplastin time (aPTT) of 1.5 to 2.5 times the control values. *Note: For women with antiphospholipid syndrome, aPTT does not accurately assess heparin anticoagulation, making the measurement of anti-factor Xa levels the preferred monitoring method*.
*   **Subcutaneous Therapy (Therapeutic):** Adjusted-dose SC UFH is given every 12 hours (usually 10,000 units or more), with doses adjusted to prolong the aPTT into the therapeutic range 6 hours postinjection. 
*   **Transition:** Intravenous anticoagulation should be maintained for at least 5 to 7 days, after which treatment is converted to subcutaneous heparin.

---

## Low Molecular Weight Heparin (LMWH)
LMWH is considered safe for use in pregnancy as it does not cross the placenta. It offers the advantage of less frequent dosing and predictable pharmacokinetics.

*   **Prophylactic Regimens:**
    *   Enoxaparin: 40 mg SC once daily.
    *   Dalteparin: 5,000 units SC once daily.
    *   Tinzaparin: 4,500 units SC once daily.
*   **Therapeutic Regimens:**
    *   Enoxaparin: 1 mg/kg every 12 hours.
    *   Dalteparin: 200 units/kg once daily OR 100 units/kg every 12 hours.
    *   Tinzaparin: 175 units/kg once daily.
*   **Target Levels:** Therapy may target an anti-Xa level in the therapeutic range of 0.6–1.0 units/mL.

---

## Warfarin (Coumarin Derivatives)
Warfarin is an oral anticoagulant that is generally contraindicated in pregnancy, especially in the first trimester, due to its ability to cross the placenta and cause severe teratogenic effects. 

*   **Teratogenicity (Category X):** Exposure can lead to Warfarin embryopathy (also known as DiSaia syndrome). Features include:
    *   Chondrodysplasia (defective cartilage formation)
    *   Stippled epiphysis
    *   Nasal hypoplasia (depressed nasal bridge)
    *   Central nervous system defects (e.g., corpus callosum agenesis, [[Congenital Toxoplasmosis|microcephaly]])
    *   [[Cataract]]
*   **Postpartum Use:** Warfarin can be safely used postpartum and does not preclude the mother from breastfeeding. It is usually overlapped with heparin for at least three days.
*   **Dosage:** An initial daily single dose of 7 mg for 2 days is adequate for induction. The daily maintenance dose is usually 5–9 mg, titrated to maintain an international normalised ratio (INR) between 2.0 and 3.0.

---

## Peripartum and Postpartum Management

### Labor and Delivery Adjustments
*   **Conversion to UFH:** Women receiving therapeutic or prophylactic LMWH should be converted to the shorter half-life UFH in the last month of pregnancy or sooner if delivery appears imminent. This is crucial to prevent the risk of a spinal or [[epidural hematoma]] if neuraxial blockade (spinal/epidural anesthesia) is administered.
*   **Discontinuation Before Delivery:** Adjusted-dose SC UFH or LMWH should be discontinued 24 to 36 hours before an induction of labor or scheduled cesarean delivery. Patients on a once-daily LMWH regimen should take only 50 percent of their normal dose on the morning of the day before delivery.
*   **Anesthesia Timing:** Neuraxial blockade should be withheld for 10 to 12 hours after the last *prophylactic* dose of LMWH, and for 24 hours after the last *therapeutic* dose.

### Postpartum Resumption
*   **Timing:** Anticoagulant therapy with heparin or warfarin may be restarted 6 hours following a vaginal delivery. However, following a cesarean delivery, full anticoagulation is withheld for at least 24 hours, and preferably 48 hours to minimize bleeding risks.
*   **Postpartum Prophylaxis:** For patients requiring extended protection, prophylactic LMWH/UFH or [[vitamin K antagonists]] are continued for 4–6 weeks with a target INR of 2.0–3.0. Initial UFH or LMWH therapy must overlap until the INR is $\ge$ 2.0 for 2 consecutive days.

---

## Alternative Agents and Interventions

*   **Fondaparinux:** A synthetic pentasaccharide that selectively inhibits factor Xa but not thrombin. It has limited transplacental passage and serves as an alternative for patients with [[heparin induced thrombocytopenia]] or heparin allergies.
*   **Thrombolysis:** Fibrinolytic agents (e.g., streptokinase, [[alteplase]]) provide rapid resolution of pulmonary clots and improve pulmonary hypertension. They are reserved for severe, life-threatening cases such as massive pulmonary embolism.
*   **Surgical/Mechanical Interventions:** 
    *   **Venous thrombectomy:** Indicated for massive iliofemoral vein thrombosis or massive pulmonary embolus.
    *   **Vena Cava Filters:** Can be used as short-term protection for patients with recurrent pulmonary embolism or when anticoagulant therapy is strictly contraindicated.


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
