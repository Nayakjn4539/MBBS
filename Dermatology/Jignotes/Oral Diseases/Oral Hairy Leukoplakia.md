---
status: pending
tags: []
subject: Dermatology
topic: Oral Diseases
up: 313
---

# Oral Hairy Leukoplakia

> [!warning] Diagram Alert
> Clinical photograph of the lateral aspect of the tongue demonstrating well-defined, white, vertically corrugated plaques

#### Etiology and Pathogenesis
*   **Causative Agent:** Exclusively induced by the [[Epstein-Barr virus]] (EBV). 
*   **Mechanism:** EBV undergoes repeated, direct infection and replication within the oral epithelium. It does not establish latency in the basal cell layer of the epithelium but is continuously shed in the oral secretions of chronically immunosuppressed patients.
*   **Target Population:** Strongly associated with significant [[immunosuppression]]. 
    *   It is seen in over one-third of patients with [[acquired immunodeficiency syndrome]] ([[AIDS]]).
    *   Also occurs in renal transplant recipients, bone marrow transplant recipients, and patients utilizing inhaled corticosteroids for chronic obstructive pulmonary disease.
    *   May present as a component of the [[immune reconstitution inflammatory syndrome]] ([[IRIS]]) following initiation of antiretroviral therapy.

#### Clinical Features
*   **Morphology:** Presents as poorly demarcated, white, corrugated (ridged/folded) plaques. Over time, these may thicken into solid, adherent white plaques.
*   **Topography:** Most characteristically located on the lateral margins of the tongue. When it affects other areas of the oral mucosa, it typically presents as simple white plaques without the classic vertical corrugations.
*   **Key Clinical Sign:** The lesions are strictly adherent and **cannot be rubbed off** or removed by firm scraping with a tongue blade.
*   **Symptoms:** Generally completely asymptomatic.

#### Histopathology
To confirm the diagnosis, a mucosal biopsy is performed. Microscopic examination of oral hairy leukoplakia reveals:
1.  **Acanthosis**: Thickening of the stratum spinosum.
2.  **Parakeratosis**: Retention of nuclei in the stratum corneum with irregular, jagged projections of [[Keratinocytes|keratin]].
3.  **Vacuolated keratinocytes**: Swollen, clear cells in the upper epithelial layers that contain the Epstein-Barr virus particles.

> [!warning] Diagram Alert
> Microscopic view of a mucosal biopsy showing marked acanthosis, parakeratosis, and ballooning vacuolated keratinocytes in the upper epidermis

#### Differential Diagnosis
It is crucial to differentiate oral hairy leukoplakia from other white lesions of the [[oral cavity]].

| Clinical Entity | Distinguishing Features |
| :--- | :--- |
| **[[Candidiasis-Oral\|Oral Candidiasis]] (Thrush)** | Can be easily rubbed off with a spatula, leaving an erythematous, bleeding base. Responds to antifungal therapy. |
| **[[Syphilis]]** | Mucous patches of secondary syphilis or [[Syphilis\|tertiary syphilis]] of the lateral tongue may simulate OHL but will be positive for *Treponema pallidum*. |
| **Benign Oral Leukoplakia** | Usually associated with tobacco/alcohol use. Lacks the typical corrugated appearance and EBV in biopsy. |
| **Black Hairy Tongue** | Discoloration and elongation of filiform papillae on the dorsal tongue, associated with smoking, antibiotics, or poor hygiene. |
| **Pseudo-OHL** | Found in normal, immunocompetent individuals. Mimics the clinical and histological picture of OHL but lacks the presence of EBV in the lesions. |

#### Diagnosis and Workup
*   **Clinical Recognition:** Identification of adherent, corrugated white plaques on the lateral tongue in a high-risk patient.
*   **Systemic Evaluation:** The sudden discovery of oral hairy leukoplakia warrants a comprehensive immunologic evaluation, specifically testing for [[human immunodeficiency virus]] ([[HIV  AIDS|HIV]]).
*   **Definitive Diagnosis:** Tissue biopsy searching for EBV within the epithelium is highly useful and confirmatory.

#### Management and Treatment
Because the condition is benign and typically asymptomatic, specific treatment directed at the lesions is often unnecessary. Management primarily focuses on the underlying immunosuppression (e.g., initiating or optimizing antiretroviral therapy for HIV infection).

If directed treatment is requested by the patient for cosmetic or comfort reasons, the following modalities are effective:
*   **Podophyllin resin:** Applied topically to the lesions for 30 seconds to 1 minute, once a month.
*   **Tretinoin gel**: Applied topically twice daily.
*   **Oral acyclovir**: Administered systemically at a high dose of 400 mg five times daily.
*   *Clinical Pearl:* Lesions of oral hairy leukoplakia have a high tendency to recur once the directed medical therapy is discontinued.

***

**Mnemonic to remember Oral Hairy Leukoplakia:**
Think of the word **HAIRY**:
*   **H** - **H**IV and immunosuppression associated
*   **A** - **A**dherent (cannot be scraped off)
*   **I** - **I**nfection by Epstein-Barr Virus (EBV)
*   **R** - **R**idged, corrugated white plaques
*   **Y** - **Y**ields vacuolated keratinocytes on biopsy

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
