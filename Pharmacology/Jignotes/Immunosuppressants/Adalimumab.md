---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1332
---

# Adalimumab

### Overview and Classification
Adalimumab is a potent immunosuppressant and a fully human IgG1 monoclonal antibody. It acts as a highly targeted biologic disease-modifying antirheumatic drug (bDMARD). By virtue of being a fully human antibody (denoted by the suffix "-umab"), it has a significantly lower risk of inducing anti-drug antibodies compared to chimeric alternatives like [[Infliximab]].

### Mechanism of Action
* Directly binds to both soluble and membrane-bound Tumor necrosis factor-alpha ([[Biological DMARDs TNF-alpha inhibitors|TNF-alpha]]), a key pro-inflammatory cytokine.
* Prevents TNF-alpha from binding to its native cell surface receptors (p55 and p75).
* Inhibits the inflammatory cascade driven by TNF, resulting in the down-regulation of macrophage and T-cell function, decreased leukocyte migration, and reduced expression of adhesion molecules.
> [!warning] Diagram Alert
> mechanism of action of adalimumab binding to TNF alpha and preventing receptor activation

### Pharmacokinetics & Dosing
* **Route of Administration:** Administered via subcutaneous injection.
* **Bioavailability:** Approximately 64% following a standard 40-mg dose.
* **Half-life (t1/2):** Approximately 2 weeks (14 days), which allows for convenient biweekly dosing during the maintenance phase.
* **Dosing Progression:** In conditions like [[inflammatory bowel disease]], induction typically requires a high starting dose (e.g., 160 mg), followed by 80 mg at week 2, and a maintenance dose of 40 mg every other week starting at week 4.

### Clinical Indications
Adalimumab is indicated for the management of multiple severe [[autoimmune diseases]] and inflammatory disorders. It can be used as monotherapy or combined with other immunosuppressants like [[Methotrexate]] to achieve synergistic anti-inflammatory effects.

| System | Clinical Indication |
| :--- | :--- |
| **Rheumatologic** | [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[Ankylosing spondylitis]], [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis\|Psoriatic arthritis]], [[Juvenile idiopathic arthritis]] |
| **Gastrointestinal** | [[Crohn's disease]], [[Ulcerative colitis]] |
| **Dermatologic** | Plaque psoriasis |

### Adverse Effects
The suppression of the immune system by targeting TNF-alpha leads to several notable and potentially severe adverse effects:
* **Infections (Most Critical):** Increases the risk of severe and [[AIDS#Opportunistic Infections|opportunistic infections]]. Highly associated with the reactivation of Latent tuberculosis and invasive fungal infections. 
* **Injection Site Reactions:** Erythema, itching, pain, and swelling at the site of the subcutaneous injection.
* **Cardiovascular:** Can worsen or precipitate Congestive heart failure.
* **Malignancies:** Associated with a potential increased incidence of lymphomas (e.g., [[Non-Hodgkin lymphoma]]) and Nonmelanoma skin cancer.
* **Neurological:** Rare reports of demyelinating disease mimicking a Multiple sclerosis-like syndrome.
* **Autoimmune:** May paradoxically induce autoantibodies resulting in Drug-induced lupus.

### Contraindications and Precautions
* **Tuberculosis Screening:** There is an absolute requirement to screen for Latent tuberculosis (using a Purified protein derivative test or Interferon-gamma release assay) prior to initiation. If positive, prophylactic antitubercular therapy must be administered first.
* **Heart Failure:** Contraindicated in patients with severe Congestive heart failure.
* **Active Infections:** Should not be initiated or continued in patients with an active, clinically important bacterial infection or viral infection.
* **Live Vaccines:** Patients currently taking Adalimumab should *not* receive [[live attenuated vaccines]] due to the risk of disseminated infection.

### Mnemonic
To easily remember the major side effects and clinical precautions for **Anti-TNF** drugs like Adalimumab, remember the acronym **TNF**:
* **T** – **T**uberculosis reactivation (Always screen first!)
* **N** – **N**eoplasms (Lymphomas, skin cancers) & **N**eurologic (Demyelinating diseases)
* **F** – **F**ailing heart (Contraindicated in severe heart failure)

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
