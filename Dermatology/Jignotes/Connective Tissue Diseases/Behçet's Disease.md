---
status: pending
tags: []
subject: Dermatology
topic: Connective Tissue Diseases
up: 159
---

# Behçet's Disease

Behçet's disease (or [[Behçet's Disease|Behçet's syndrome]]) is a chronic, relapsing variable vessel vasculitis that frequently presents with a classic triad of oral, genital, and ocular manifestations. The disease is characterized by intermittent recurrent flares that can be lifelong.

### **Clinical Features**
The clinical presentation involves multiple organ systems, with mucosal and cutaneous lesions being the most prominent early signs:
*   **Oral aphthous ulcers**: Highly characteristic, painful ulcers that present with a necrotic floor surrounded by an erythematous halo, frequently affecting the palate and other oral mucosa.
*   **Genital ulcers**: Painful, recurrent ulcerative lesions on the genitalia.
*   **Ocular lesions**: Manifest primarily as [[anterior uveitis]], [[posterior uveitis]], and their sequelae, which can progress to [[blindness]].
*   **[[Vitamin A#Cutaneous Lesions|Cutaneous lesions]]**: Present typically as pustular vasculitic lesions.
*   **Gastrointestinal lesions**: Patients can develop intestinal ulcers that complicate the disease course.

> **Mnemonic for Clinical Features:** 
> Remember **"Behçet's MAGIC PICS"**:
> *   **M**outh ulcers (Oral aphthae)
> *   **A**rthritis (Bowel-associated dermatosis-arthritis syndrome overlap)
> *   **G**enital ulcers
> *   **I**ntestinal ulcers
> *   **C**utaneous pustular lesions
> *   **P**athergy test positive
> *   **I**nflamed eyes (Uveitis)
> *   **C**NS impairment (Neurologic complications)
> *   **S**evere thromboses

### **Major Complications**
Without adequate management, the chronic relapsing nature of this condition can lead to severe morbidity. Major complications include:
1.  **Blindness** (secondary to progressive, untreated ocular involvement).
2.  **Neurologic impairment**.
3.  **Vascular thromboses**.

### **Diagnosis & Evaluation**
Because there is no pathognomonic laboratory test for Behçet's disease, the diagnosis is primarily established using validated clinical criteria.

*   **Revised International Criteria (2007)**: A diagnosis of Behçet's syndrome is made when a patient reaches a score of *3 points*. Ocular lesions (including posterior uveitis, anterior uveitis, and sequelae) hold significant diagnostic weight and account for 2 points on their own.
*   **Pathergy test**: 
    *   *Procedure:* Inject 0.1 mL of normal saline solution intradermally or prick the skin with a sterile needle.
    *   *Positive result:* A pustule appears at the puncture site within 24 hours.
    *   *Limitations:* The test is not universally reliable and may be negative in well-documented cases. If initially negative, it should be repeated at two to five different points before confirming a negative result.
    *   *Cross-positivity:* A positive pathergy test is not exclusive to Behçet's disease; it is also observed in [[Adnexal Tumours|pyoderma gangrenosum]], [[Sweet syndrome]], and bowel-associated dermatosis-arthritis syndrome.

> [!warning] Diagram Alert
> flowchart depicting the diagnostic criteria scoring system for behcet's disease

### **Differential Diagnosis**
The mucocutaneous and systemic findings of Behçet's disease require careful differentiation from other blistering, infectious, and autoimmune conditions.

| Disease Category | Differential Diagnoses |
| :--- | :--- |
| **Infectious & Oral** | Herpetic stomatitis, aphthous stomatitis, oral cancer |
| **Vesiculobullous/Reactive** | [[Pemphigus]], [[Stevens-Johnson syndrome]] ([[erythema multiforme]]) |

### **Associations and Genetics**
*   **MAGIC syndrome**: Represents a clinical overlap of **M**outh **A**nd **G**enital ulcers with **I**nflamed **C**artilage, linking the features of Behçet's disease with [[relapsing polychondritis]].
*   **Genetic Susceptibility**: Polymorphisms in the **TRAF5 gene** and **TRAF3IP2 gene** are strongly associated with Behçet's disease. These exact same genetic polymorphisms are also shared with Vogt-Koyanagi-Harada syndrome.

### **Treatment and Management**
Therapy aims to suppress inflammation, prevent organ damage, and manage acute flares. Treatment strategies escalate based on the severity and refractoriness of the disease:
*   **Severe or Refractory Disease**: **[[Methotrexate]]** is highly effective and is typically administered at a weekly oral dose of 7.5–20 mg.
*   **Alternative and Advanced Systemic Therapies**:
    *   Systemic corticosteroids
    *   [[Azathioprine]]
    *   [[Chlorambucil]]
    *   [[Cyclosporine]]
    *   Interferon alfa
    *   Tumor necrosis factor antagonists (TNF antagonists)
    *   [[Cyclophosphamide]]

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
