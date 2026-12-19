---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 439
---

# Lymphopenia

### Definition
Lymphopenia (also referred to as lymphocytopenia) is defined as an abnormal reduction in the absolute lymphocyte count in the [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]]. 
*   **In adults:** Lymphocyte count below 1,500/cu mm (1.5 × 10^9/L).
*   **In children:** Lymphocyte count below 3,000/cu mm (3 × 10^9/L).

### Etiopathogenesis and Causes
A reduction in the number of circulating [[lymphocytes]] can result from decreased production in the bone marrow or [[thymus]], increased destruction, or abnormal redistribution/sequestration in the tissues. 

**Major Causes of Lymphopenia:**
*   **Iatrogenic/Therapeutic Interventions:**
    *   **High dose [[Topical and Systemic Corticosteroids|corticosteroids]]:** Induces lymphocyte apoptosis and alters their recirculation.
    *   **Irradiation:** Lymphocytes are highly radiosensitive, leading to rapid depletion following radiation therapy.
    *   **Cytotoxic [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]]:** Causes generalized marrow suppression.
*   **Infectious Diseases:**
    *   **[[Acquired immunodeficiency syndrome]] ([[AIDS]]):** The [[Human immunodeficiency virus]] ([[HIV  AIDS|HIV]]) selectively infects and destroys CD4+ T cells, leading to profound lymphopenia and immunosuppression.
*   **Bone Marrow Failure Syndromes:**
    *   **Aplastic anaemia:** Characterized by generalized marrow hypocellularity, resulting in pancytopenia (including a decrease in lymphocytes).
*   **Malignancies:**
    *   **[[Hodgkin lymphoma]]:** Often associated with a relative depletion of circulating lymphocytes and impaired cell-mediated immunity, especially in the lymphocyte depleted Hodgkin lymphoma subtype.
*   **Autoimmune Disorders:**
    *   **[[Systemic lupus erythematosus]] (SLE):** Characterized by the production of autoantibodies, including antilymphocyte antibodies, leading to immune-mediated destruction of lymphocytes. 
*   **Primary (Congenital) Immunodeficiencies:**
    *   Defects in lymphocyte maturation and activation (e.g., [[Severe combined immunodeficiency]] (SCID), [[DiGeorge syndrome]], [[Wiskott-Aldrich syndrome]]).

**Mnemonic to remember the common causes of Lymphopenia:** **"SAHAI"**
*   **S** - **S**teroids (high dose) / **S**LE
*   **A** - **A**plastic anaemia 
*   **H** - **H**odgkin lymphoma / **H**IV
*   **A** - **A**IDS
*   **I** - **I**rradiation 

### Clinical and Laboratory Evaluation
Patients with isolated lymphopenia may be asymptomatic, but severe or prolonged depletion makes the patient highly susceptible to opportunistic bacterial, viral, and fungal infections.

*   **Complete blood count (CBC):** Reveals a low absolute lymphocyte count calculated from the total leukocyte count and differential.
*   **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral blood smear]]:** Useful to rule out associated cytopenias (e.g., in aplastic anaemia) or morphologic abnormalities.
*   **Flow cytometry:** Employed for lymphocyte subset enumeration to identify specific deficiencies (e.g., monitoring CD4+ T cell count in HIV patients).
*   **Bone marrow aspiration and biopsy:** Indicated to evaluate for bone marrow failure or infiltrative marrow diseases if concurrent cytopenias are present.

> [!warning] Diagram Alert
> Flowchart depicting the diagnostic algorithm for evaluating a patient with lymphopenia, from initial CBC and peripheral smear to specific targeted tests like HIV serology, ANA profile, and flow cytometry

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
