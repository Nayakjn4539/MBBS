---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 128
---

# Hematological Abnormality

# Hematological Abnormalities in the Newborn

Hematological problems in the neonatal period most frequently encompass polycythemia, anemia, and bleeding disorders such as vitamin K deficiency bleeding.

## Polycythemia
*   **Pathogenesis**: Placental insufficiency stimulates erythropoiesis, which results in polycythemia, especially in IUGR neonates. It can also be secondary to placental transfusion, such as in delayed cord clamping.
*   **Definition**: A central "spun" hematocrit greater than 65%.
*   **Pathophysiology**: High hematocrit increases blood viscosity, leading to decreased organ perfusion and sluggish microcirculation.
*   **Clinical Manifestations**: Findings are largely systemic and include jitteriness, [[Respiratory distress syndrome\|respiratory distress]], cardiac failure, feeding intolerance, [[Hypoglycemia in neonate|hypoglycemia]], [[hypocalcemia]], and [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]]. In rare instances, it may cause renal vein thrombosis.
*   **Management**:
    *   Ensure adequate hydration.
    *   Symptomatic infants or asymptomatic infants with a hematocrit > 75% require a partial exchange transfusion.
    *   This procedure involves the removal of 25 to 50 mL/kg of blood and replacement with normal saline or 5% salt-poor albumin to reduce the hematocrit.

## Anemia of Prematurity
*   **Pathogenesis**: The accelerated destruction of fetal red blood cells, a low [[Red Cells|reticulocyte count]], and the inadequate response of the bone marrow to [[erythropoietin]] collectively cause anemia of prematurity. Additionally, the need for frequent blood sampling strongly predisposes low birth weight (LBW) neonates to severe anemia.
*   **Management**:
    *   All LBW neonates should receive iron supplementation at a dose of 2–3 mg/kg starting from 2 months until 2 years of age.
    *   Blood sampling should be strictly minimized.
    *   Blood transfusions are administered according to institutional protocols based on symptomatic need.

## Vitamin K Deficiency Bleeding (VKDB)
Previously known as Hemorrhagic disease of the newborn, this condition occurs due to a transient deficiency of vitamin K-dependent coagulation factors (Factors II, VII, IX, and X).
*   **Etiology**:
    *   Minimal transplacental [[Vitamin K|vitamin K]] transmission from mother to fetus.
    *   Limited hepatic storage of vitamin K.
    *   The plasma half-life of vitamin K is short (<72 hours).
    *   Low vitamin K concentration in [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]] (15 mcg% compared to 60 mcg% in cow’s milk).
    *   Delayed gut colonization with bacterial organisms, leading to lower endogenous vitamin K synthesis.
    *   Aggravated by maternal intake of certain drugs.
*   **Clinical Presentation**:
    *   **Early onset**: Occurs within the first 24 hours of life or in utero. Characterized by severe, life-threatening bleeds. Strongly associated with maternal intake of drugs that interfere with vitamin K (e.g., barbiturates, warfarin, INH, phenytoin, phenobarbitone, broad-spectrum antibiotics).
    *   **Classical**: The most common presentation, occurring between day 2 and day 5 of life. Manifests as gastrointestinal hemorrhage, oozing from the umbilicus, and bleeding from circumcision or puncture sites. It is usually not severe and is readily managed with vitamin K alone.
    *   **Late onset**: Presents between 15 days and 3 months of age. Exclusively seen in breastfed infants who did not receive vitamin K prophylaxis at birth, or in those with biliary atresia or [[cystic fibrosis]]. It is often life-threatening, with intracranial hemorrhage being a common presentation (20% mortality).
*   **Diagnosis**:
    *   Unlike neonates with disseminated intravascular coagulation (DIC), neonates with VKDB typically do not appear ill.
    *   Laboratory tests show prolonged bleeding time (BT), clotting time (CT), prothrombin time (PT), and activated partial thromboplastin time (aPTT).
    *   Levels of PIVKA (protein induced in vitamin K absence) can be estimated, though not routinely done.
*   **Prevention**: Universal prophylactic administration of vitamin K1 (phytomenadione) at birth: 1 mg IM for term babies and 0.5 mg IM for preterm babies.
*   **Management**:
    *   Parenteral administration of intravenous vitamin K (1–2 mg stat, repeated after 6–8 hours if necessary). Intramuscular injections should be avoided to prevent hematoma formation.
    *   [[Blood|Fresh frozen plasma]] (10–15 mL/kg) is indicated for severe, life-threatening bleeding to quickly replace clotting factors.
    *   Packed cell transfusion is required if there is severe blood loss or shock.

## Approach to a Bleeding Neonate
The hemostatic mechanisms in neonates differ from older children due to decreased activity of several clotting factors, decreased platelet function, and an underdeveloped response to clot formation.

> [!warning] Diagram Alert
> Algorithm for the diagnostic approach and management of a bleeding neonate

*   **Clinical Differentiation**:
    *   *Platelet bleed*: Presents with petechiae, ecchymosis, and mucosal bleeding.
    *   *Clotting factor deficiency or DIC*: Presents with large bruises and bleeding into vital organs.
    *   *Apt Test*: In a well neonate, fresh bleeding from the GI tract must be differentiated from swallowed maternal blood. The bloody stool/vomitus is mixed with sterile water, centrifuged, and 0.25% sodium hydroxide is added. Maternal blood (HbA) changes to yellow-brown, while fetal blood (HbF) remains pink.
*   **Common Etiologies**:
    *   **Platelet-related**: Neonatal alloimmune thrombocytopenia (destruction of neonatal platelets by maternal antibodies), infections, DIC.
    *   **Coagulation-related**: VKDB, [[hemophilia]], liver disease.
*   **Empirical Treatment (If cause is unknown)**:
    *   Administer Vitamin K (1 mg IV/IM) if the neonate did not receive it at birth or if the status is unknown.
    *   Infuse Fresh frozen plasma (10 mL/kg) to replace all clotting factors.
    *   Administer [[Platelets]] (10 mL/kg) depending on the clinical scenario: 
        *   Count < 25,000/mm³ with no bleeding.
        *   Count < 50,000/mm³ with bleeding, presurgery, DIC, or drug-induced.
        *   Count < 100,000/mm³ for major bleeding or major surgery.
    *   Transfuse Whole blood or Packed RBCs in cases of severe ongoing blood loss.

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
