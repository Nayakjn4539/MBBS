---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 501
---

# Acute Immune Thrombocytopenic Purpura

### Definition
[[Immune Thrombocytopenic Purpura]] (ITP), also known as **idiopathic thrombocytopenic purpura** or **primary immune thrombocytopenic purpura**, is an acquired hemorrhagic disorder characterized by isolated [[Drug Induced Thrombocytopenia|thrombocytopenia]] (low platelet count) in the absence of any other underlying causes or systemic diseases. 

### Pathogenesis
The underlying mechanism is a **[[Type II hypersensitivity reaction]]** involving immunological destruction of platelets.
*   **Autoantibody Formation:** Abnormal autoantibodies (usually **[[IgG]]**) are produced by plasma cells in the [[spleen]].
*   **Target Antigens:** These antibodies are specifically directed against platelet membrane glycoproteins, most commonly the **GPIIb/IIIa complex** or the **GPIb/IX complex**.
*   **Platelet Destruction:** The antibody-coated platelets circulate in the blood and are recognized by the Fc receptors on splenic macrophages. This leads to rapid phagocytosis and premature destruction of platelets in the spleen. 

> [!warning] Diagram Alert
> Flowchart depicting the pathogenesis of ITP, starting from autoantibody production in the spleen, binding to platelet glycoproteins, to the eventual phagocytosis by splenic macrophages.

### Clinical Features of Acute ITP
Acute ITP is the most common form of ITP in the pediatric population and typically presents with a classic clinical picture:
*   **Age of Onset:** Most commonly seen in children.
*   **Antecedent History:** Usually preceded by a **viral infection** (such as [[rubella]], [[HSV Infection|varicella]], or a nonspecific upper respiratory tract infection) approximately 1 to 3 weeks prior to the onset of symptoms.
*   **Bleeding Manifestations:** Patients present with sudden onset of mucocutaneous bleeding:
    *   **Petechiae**: Pinpoint, non-blanching red spots on the skin.
    *   **[[Hemorrhagic Disorders|Purpura]]** and **ecchymoses** (bruises).
    *   Mucosal bleeding such as [[Vitamin K|epistaxis]] (nosebleeds) and gum bleeding.
*   **Severe Complications:** Intracranial hemorrhage is rare but is the most feared and potentially fatal complication (usually occurring when the platelet count drops below 10,000/cu mm).
*   **Organomegaly:** Characteristically, there is **no splenomegaly** or lymphadenopathy. If either is present, alternative diagnoses (like [[leukemia]]) must be strongly considered.

### Laboratory Findings
A meticulous evaluation of the hematological parameters is essential for diagnosing ITP.

*   **Complete Blood Count (CBC):**
    *   **Platelet count:** Markedly reduced, often falling below 20,000 to 50,000/cu mm.
    *   **RBCs and WBCs:** Hemoglobin, hematocrit, and total leukocyte counts are characteristically **normal** (unless there has been severe acute blood loss leading to secondary anemia).
*   **Peripheral Blood Smear:**
    *   Shows true thrombocytopenia.
    *   Presence of **giant platelets** or **large platelets** (reflecting accelerated release of immature platelets from the bone marrow to compensate for peripheral destruction).
    *   Normal red and white blood cell morphology.
*   **Coagulation Profile:**
    *   **Bleeding time (BT):** *Prolonged* (reflecting the primary hemostatic defect due to low platelets).
    *   **Prothrombin time (PT):** *Normal*.
    *   **Activated partial thromboplastin time (aPTT):** *Normal*.
*   **Bone Marrow Examination:**
    *   Bone marrow aspiration usually reveals a **normocellular** or **hypercellular** marrow.
    *   **Megakaryocytes:** Increased in number, often appearing young or immature with single nuclei and diminished cytoplasmic budding, signifying a compensatory response to peripheral platelet destruction.
    *   Erythroid and myeloid lineages are normal.

### Differences Between Acute and Chronic ITP

| Feature | Acute ITP | Chronic ITP |
| :--- | :--- | :--- |
| **Age Group** | Predominantly children | Predominantly adults (20-40 years) |
| **Gender Predilection** | Males = Females | Females > Males |
| **Antecedent Infection** | Very common (usually viral) | Rare |
| **Onset** | Abrupt / Sudden | Insidious / Gradual |
| **Duration** | < 6 months (self-limiting) | > 6 months (often lifelong) |
| **Spontaneous Remission** | Very high (approx. 80-90%) | Uncommon |

### Mnemonic for ITP
To easily recall the salient features of Acute ITP, remember **ITP**:
*   **I** – **I**nfection preceded (Viral illness 1-3 weeks prior)
*   **T** – **T**hrombocytopenia (Isolated low platelets, normal PT/aPTT)
*   **P** – **P**etechiae and **P**urpura (Skin and mucosal bleeding, no splenomegaly)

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
