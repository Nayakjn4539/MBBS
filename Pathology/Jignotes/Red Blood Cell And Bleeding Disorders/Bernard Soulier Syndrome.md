---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 506
---

# Bernard Soulier Syndrome

### Bernard-Soulier Syndrome

**Bernard-Soulier syndrome (BSS)** is a rare, inherited, qualitative platelet disorder characterized by a defect in platelet adhesion. It is a critical differential diagnosis in patients presenting with mucocutaneous bleeding and giant platelets on a [[Myelophthisic Anemia#Peripheral Blood Smear|peripheral blood smear]].

#### Etiopathogenesis
*   **Inheritance:** Autosomal recessive.
*   **Primary Defect:** Quantitative or qualitative deficiency of the glycoprotein Ib-IX complex (GpIb-IX) on the surface of platelets.
*   **Mechanism:** The GpIb-IX receptor is essential for the initial tethering and adhesion of platelets to the exposed [[Platelets|von Willebrand factor]] (vWF) in the subendothelial matrix following vascular injury. Without this receptor, primary hemostasis fails, leading to defective platelet plug formation.

> [!warning] Diagram Alert
> schematic diagram illustrating the interaction between the platelet gpib-ix receptor and von willebrand factor on the damaged subendothelium

#### Clinical Features
Patients typically present with symptoms of defective primary hemostasis from childhood, which include:
*   Epistaxis (nosebleeds)
*   Gingival bleeding
*   Petechiae and purpura
*   Menorrhagia (heavy menstrual bleeding)
*   Excessive bleeding following minor trauma or surgical procedures

#### Laboratory Diagnosis
The diagnosis of [[Bernard Soulier Syndrome#Bernard-Soulier Syndrome|Bernard-Soulier syndrome]] relies on a combination of basic hematology parameters and specialized [[platelet function tests]].

**1. Complete Blood Count (CBC) and Red Cell Indices:**
*   **Platelet Count:** Can be normal or mildly decreased (mild [[Drug Induced Thrombocytopenia|thrombocytopenia]]).
*   **Mean Platelet Volume (MPV):** Increased (>11 fl).

**2. Peripheral Blood Smear (PBS):**
*   Demonstrates characteristic **giant platelets** (platelets that are as large as, or larger than, normal red blood cells).

> [!warning] Diagram Alert
> peripheral blood smear highlighting giant platelets compared to surrounding normal red blood cells

**3. Screening Coagulation Tests:**
*   **Bleeding Time (BT):** Markedly prolonged (reflecting the defect in primary hemostasis).
*   **[[Abnormalities of Coagulation|Prothrombin Time]] (PT):** Normal.
*   **Activated Partial Thromboplastin Time (APTT):** Normal.

**4. Platelet Aggregation Studies:**
*   **Normal Aggregation:** Platelets aggregate normally in response to standard agonists like Adenosine Diphosphate, [[epinephrine]], and [[Alveolar-Capillary Membrane\|collagen]].
*   **Abnormal Aggregation:** Platelets fail to aggregate in response to **ristocetin**.
*   **Correction Test:** Unlike [[von Willebrand disease]] (where adding normal plasma corrects the ristocetin-induced aggregation because the plasma supplies the missing vWF), the addition of normal plasma in BSS yields **no correction**. This confirms that the defect lies intrinsically within the platelet receptor, not the plasma.

**5. Flow Cytometry:**
*   Definitive diagnosis can be confirmed via flow cytometry demonstrating absent or markedly reduced expression of CD42b (the standard marker for GpIb).

#### Laboratory Findings Summary Table

| Laboratory Parameter | Finding in Bernard-Soulier Syndrome |
| :--- | :--- |
| **Platelet Count** | Normal to mildly decreased |
| **Mean Platelet Volume (MPV)** | Increased (>11 fl) |
| **Peripheral Smear** | Presence of giant platelets |
| **Bleeding Time** | Prolonged |
| **PT and APTT** | Normal |
| **Aggregation with ADP / Epinephrine** | Normal |
| **Aggregation with Ristocetin** | Absent / Abnormal |
| **Ristocetin + Normal Plasma** | Fails to correct |

#### Easy-to-Remember Mnemonics
*   **B**ernard-**S**oulier = **B**ig **S**uckers (refers to the uniquely **Big/Giant platelets** seen on the smear).
*   **B**ernard-**S**oulier = **B**inding **S**tops (defect in initial **adhesion/binding** via GpIb-IX).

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
