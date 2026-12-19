---
status: pending
tags: []
subject: Physiology
topic: Platelets And Their Role In Hemostasis
up: 468
---
# Platelet Dysfunctions

[[Platelets]] (or thrombocytes) are critical cellular fragments derived from bone marrow megakaryocytes that are responsible for the formation of the temporary hemostatic plug during primary [[hemostasis]]. The normal platelet count ranges from 150,000 to 400,000/mm³ of blood. 

Dysfunctions of platelets can be broadly classified into **Quantitative disorders** (abnormal number of platelets) and **Qualitative disorders** (abnormal platelet function). 

---

#### 1. Quantitative Platelet Disorders

A normal platelet count is essential for intact hemostatic mechanisms. Significant prolongation of bleeding time occurs when the count drops below the critical threshold of 50,000/mm³.

**A. Thrombocytopenia**
Thrombocytopenia refers to an abnormally low platelet count in the blood. It leads to a failure in forming the platelet plug, presenting clinically with spontaneous bleeding.

*Mnemonic to remember causes of Thrombocytopenia: **"CHAMPS ID"***
*   **C**ytotoxic chemotherapy
*   **H**ereditary / **H**IV
*   **A**plastic anemia / **A**cute leukemia
*   **M**assive transfusion
*   **P**urpura (ITP)
*   **S**plenomegaly (Hypersplenism)
*   **I**rradiation of bone marrow
*   **D**rugs

| Category | Specific Causes |
| :--- | :--- |
| **Hereditary** | [[Aplastic Anemia\|Fanconi anemia]], [[Alport syndrome]], May-Hegglin anomaly. |
| **Destruction / Sequestration** | [[Spleenomegaly and Hypersplenism#Hypersplenism\|Hypersplenism]], Idiopathic thrombocytopenic purpura (ITP). |
| **Decreased Production** | [[Aplastic anemia]], Acute leukemia, bone marrow irradiation, cytotoxic chemotherapy. |
| **Drug-Induced** | [[Heparin]], [[Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine\|Quinidine]], [[quinine]], [[rifampicin]]. |
| **Other** | [[HIV  AIDS\|HIV infection]], massive transfusion of stored blood. |

**B. Thrombocytosis**
Thrombocytosis is an abnormal increase in the platelet count.

| Category | Specific Causes |
| :--- | :--- |
| **Myeloproliferative Disorders** | Essential thrombocythemia, [[Polycythemia vera]], [[Chronic myeloid leukemia]] (CML). |
| **Reactive / Secondary** | [[Iron deficiency anemia]], following [[splenectomy]], malignancies, acute blood loss, post-surgery, chronic infections. |
| **Drug-Induced** | [[Vincristine]], [[epinephrine]]. |

---

#### 2. Qualitative Platelet Disorders

Qualitative disorders occur when the platelet count is normal, but the platelets fail to function (adhere, aggregate, or release granules) properly.

*   **[[von Willebrand Disease]] (vWD):** A congenital bleeding disorder caused by a deficiency of [[Platelets\|von Willebrand factor]] (vWF). This factor is necessary for proper platelet adhesion to the subendothelium. The disease not only reduces platelet adhesion but also lowers the plasma level of [[Coagulation Cascade)|Factor VIII]].
*   **Thrombasthenia (Glanzmann's thrombasthenia):** A disorder characterized by defective platelet aggregation.
*   **[[Bernard Soulier Syndrome#Bernard-Soulier Syndrome|Bernard-Soulier syndrome]]:** A disorder characterized by defective platelet adhesion.
*   **Acquired Functional Defects:** The use of antiplatelet drugs like [[aspirin]] irreversibly inhibits the enzyme cyclooxygenase, reducing the formation of thromboxane A2 and thereby inhibiting platelet aggregation.

---

#### 3. Idiopathic Thrombocytopenic Purpura (ITP)

Idiopathic thrombocytopenic purpura (ITP) is a prominent acquired autoimmune disorder leading to isolated thrombocytopenia.

*   **Pathogenesis:** Patients develop autoantibodies directed against their own platelets. These antibody-coated platelets are recognized as abnormal and prematurely destroyed by macrophages in the [[spleen]]. 
*   **Clinical Features:** 
    *   Spontaneous bleeding into the skin manifesting as petechiae (pinpoint hemorrhages) or [[Hemorrhagic Disorders|ecchymoses]] (bruises).
    *   Mucosal bleeding, commonly presenting as [[Vitamin K|epistaxis]] (nosebleeds) or bleeding from the gums.
*   **Diagnosis:**
    *   Markedly decreased platelet count associated with [[Definition and Classification of Anemia|anemia]].
    *   Presence of anti-platelet antibodies in the serum.
    *   Bone marrow aspiration reveals an increased number of megakaryocytes (the bone marrow attempts to compensate for peripheral destruction).

> [!warning] Diagram Alert
> Pathogenesis of ITP showing platelet destruction in the spleen by antiplatelet antibodies
> [!warning] Diagram Alert
> Bone marrow smear showing increased megakaryocytes in a patient with ITP

---

#### 4. Diagnostic Tests for Platelet Functions

To assess defects in the formation of the temporary hemostatic plug, the following [[platelet function tests]] are utilized:

1.  **Platelet Count:** Essential for assessing bleeding disorders. Normal is 150,000–400,000/mm³. A count below 50,000/mm³ constitutes a critical risk for significant bleeding.
2.  **Bleeding Time (BT):** Assesses the functional capability of platelets to form a plug.
    *   *Duke method:* Normal is 1 to 5 minutes.
    *   *Ivy method:* Normal is 5 to 11 minutes.
3.  **Capillary Fragility Test (Tourniquet Test):** Measures the ability of capillaries to withstand increased stress. A blood pressure cuff is inflated to 100 mm Hg for 5 minutes. The appearance of more than 10 petechiae in the forearm indicates capillary weakness or thrombocytopenia.
4.  **Platelet Aggregation Test:** Measures the ability of platelets to clump together in response to agonists (e.g., ADP, collagen).
5.  **Platelet Adhesiveness Test:** Evaluates platelet retention as blood passes through a glass bead column. Normal retention is 75% to 95%. It is abnormal in several platelet functional disorders.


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
