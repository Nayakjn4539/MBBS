---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 500
---

# Chronic Immune Thrombocytopenic Purpura

### Chronic Immune Thrombocytopenic Purpura (ITP)

Chronic Immune Thrombocytopenic Purpura (also known as Idiopathic Thrombocytopenic Purpura or Primary Immune Thrombocytopenic Purpura) is an acquired autoimmune disorder characterized by isolated [[Drug Induced Thrombocytopenia|thrombocytopenia]] (low platelet count) in the absence of other identifiable underlying causes. It is the most common form of thrombocytopenia caused by peripheral immune-mediated destruction of [[platelets]].

#### Classification and Aetiology
The condition can be categorized based on its aetiology:
*   **Primary ITP**: Idiopathic in nature, occurring without any recognizable underlying disease.
*   **Secondary ITP**: Associated with underlying systemic conditions, such as [[Systemic Lupus Erythematosus]] (SLE), [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]], or chronic infections (e.g., [[Human Immunodeficiency Virus]] and [[Hepatitis C]]).

ITP is also divided clinically into two main variants based on duration and patient demographics:

| Feature | Acute ITP | Chronic ITP |
| :--- | :--- | :--- |
| **Target Age Group** | Children (< 10 years) | Adults (typically 20–40 years, usually females) |
| **Duration of Disease** | < 6 months | > 6 months |
| **Antecedent History** | Often follows a viral infection | Insidious onset; usually no prior infection |
| **Clinical Course** | Usually self-limiting and resolves | Chronic, relapsing and remitting course |

#### Pathogenesis
> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of ITP, showing IgG autoantibody production, binding to platelet membrane glycoproteins, and subsequent destruction by splenic macrophages via Fc receptors

The underlying mechanism of Chronic ITP is a classic example of a **[[Type II Hypersensitivity reaction]]** (antibody-mediated cellular destruction).
1.  **Autoantibody Production:** Plasma cells, predominantly residing in the [[spleen]], produce IgG autoantibodies.
2.  **Target Antigens:** In patients with Chronic ITP, approximately 75% of these autoantibodies are directed against specific platelet membrane glycoproteins (GPs), most commonly the **GPIIb/IIIa complex** or the **GPIb/IX complex**.
3.  **Platelet Sensitization:** The IgG autoantibodies bind directly to the circulating platelets.
4.  **Platelet Destruction:** The antibody-coated platelets act as targets for splenic macrophages. These [[macrophages]] consume the sensitized platelets via their Fc receptors, leading to premature platelet clearance and profound thrombocytopenia. 

#### Clinical Features
Patients generally present with signs of mucocutaneous bleeding, reflecting a defect in primary haemostasis:
*   **Petechiae**: Pinpoint haemorrhages (1–2 mm) typically seen in dependent areas.
*   **[[Hemorrhagic Disorders|Purpura]]**: Slightly larger, purplish haemorrhagic spots (>3 mm to 1 cm).
*   **Ecchymoses**: Larger bruises resulting from minor trauma.
*   **Mucosal Bleeds**: [[Etiology and Management of Epistaxis|Epistaxis]] (nosebleeds), bleeding from gums, and menorrhagia (heavy menstrual bleeding).
*   *Key Clinical Note:* **[[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]]** is characteristically *absent* in [[Acute Immune Thrombocytopenic Purpura|ITP]]. If a significantly enlarged spleen is palpated, alternative diagnoses such as leukaemia, [[lymphoma]], or [[Spleenomegaly and Hypersplenism#Hypersplenism|hypersplenism]] should be considered.

#### Laboratory Diagnosis
*   **Complete Blood Count (CBC) & [[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral Blood Smear]]**:
    *   **Platelet Count**: Markedly reduced.
    *   **Platelet Morphology**: The peripheral smear typically shows large, giant platelets (megathrombocytes). This reflects a state of increased bone marrow turnover and the premature release of young platelets.
    *   **Red Blood Cells & White Blood Cells**: Usually normal. Normal RBC morphology is maintained unless there is significant secondary blood loss leading to iron deficiency anaemia.
*   **Bone Marrow Aspiration**:
    *   Overall cellularity is normal.
    *   **Megakaryocytes**: Normal or increased in number. This is a compensatory megakaryocytic hyperplasia in response to the peripheral destruction of platelets.
    *   The megakaryocytes may appear immature with single, non-lobulated nuclei.
*   **Coagulation Profile**:
    *   **Bleeding Time (BT)**: Prolonged (due to the quantitative defect in primary haemostasis).
    *   **[[Abnormalities of Coagulation|Prothrombin Time]] (PT)**: Normal.
    *   **Activated Partial Thromboplastin Time (Activated Partial Thromboplastin Time)**: Normal.

*Mnemonic:*
To remember the key pathological and laboratory findings of ITP, remember **"ITP"**:
*   **I** – **I**ncreased megakaryocytes in the bone marrow.
*   **T** – **T**hrombocytopenia (isolated) with prolonged bleeding **T**ime.
*   **P** – **P**T and APTT are perfectly normal.

#### Treatment Principles (Pathological Context)
*   **Immunosuppression**: Corticosteroids to reduce autoantibody production.
*   **Intravenous Immunoglobulins (IVIG)**: Blocks the Fc receptors on splenic macrophages, preventing them from phagocytosing the antibody-coated platelets.
*   **[[Splenectomy]]**: Provides a definitive cure in refractory cases by serving a dual purpose—it removes the primary source of autoantibody production (splenic plasma cells) and eliminates the primary site of platelet destruction (splenic macrophages).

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
