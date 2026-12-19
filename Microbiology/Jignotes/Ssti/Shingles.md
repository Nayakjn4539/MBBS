---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 580
---

# Ssti > Shingles

### Shingles (Herpes Zoster)

**Shingles**, or **Herpes Zoster**, is a localized, painful, vesicular rash resulting from the reactivation of the latent [[Varicella-Zoster Virus]] (VZV). It is classified clinically as a viral skin and soft tissue infection (SSTI) with major neurological involvement. 

#### Etiology and Pathogenesis
*   **Causative Agent**: Varicella-Zoster Virus (also known as Human Herpesvirus 3 or HHV-3). It is an enveloped, double-stranded DNA virus belonging to the *Alphaherpesvirinae* subfamily.
*   **Primary Infection**: Initial exposure to VZV causes varicella ([[Chickenpox]]), typically in childhood. Following the resolution of chickenpox, the virus establishes a lifelong latent infection.
*   **Site of Latency**: The virus lies dormant within sensory ganglia—most commonly the trigeminal ganglia, as well as thoracic and lumbar dorsal root ganglia.
*   **Reactivation Mechanism**: Decreased cell-mediated immunity (due to advancing age, immunosuppressive diseases like [[AIDS]], hormonal changes, or physical nerve damage) triggers reactivation.
*   **Viral Dissemination**: Newly replicated virions travel *centrifugally* down the sensory nerve axon to the specific skin area innervated by that nerve (dermatome), leading to epithelial infection and typical vesicular eruptions.

> [!warning] Diagram Alert
> schematic of a sensory nerve ganglion showing latent varicella-zoster virus reactivating and traveling down the sensory axon to produce a clustered vesicular rash on the corresponding skin dermatome

#### Clinical Features
*   **Prodromal Stage**: The classic eruptive phase is often preceded by 1 to 2 days of sensory nerve symptoms, including severe burning pain, tingling, and paraesthesias localized to the affected dermatome.
*   **Rash Distribution**: Eruptions are characteristically **unilateral and segmental** (strictly confined to a single dermatome and rarely crossing the body's midline). Head, neck, and trunk are the most common affected sites.
*   **Lesion Evolution**: 
    1.  Starts as erythematous macules
    2.  Evolves into raised papules
    3.  Develops into clear fluid-filled vesicles (often displaying an umbilicated roof)
    4.  Vesicles become cloudy, rupture, and form dry crusts (scabs) over 48 hours to 7 days.

> **Mnemonic for VZV Lesion Evolution**:
> **M**any **P**atients **V**isit **C**linics
> **M**acules → **P**apules → **V**esicles → **C**rusts

#### Complications of Herpes Zoster
The severity of shingles and its complications increases significantly with age and in the presence of immunodeficiency.

| Complication | Pathological Presentation |
| :--- | :--- |
| **Post-herpetic neuralgia (PHN)** | The most common complication, especially in the elderly. Characterized by debilitating, severe local pain that persists for months to years after the skin lesions have completely healed. |
| **[[Zoster ophthalmicus]]** | Involvement of the ophthalmic branch of the [[trigeminal nerve]]. Presents with unilateral, painful crops of vesicles surrounding the eye, potentially causing corneal scarring and blindness. |
| **[[HSV Infection\|Ramsay Hunt Syndrome]]** | Involves the geniculate ganglion of the [[facial nerve]]. Classically presents as a triad of facial nerve palsy, and vesicles on the [[tympanic membrane]], external auditory meatus, and the tongue. |
| **Visceral Disease** | Deep organ involvement, particularly varicella pneumonia, which is a rare but major cause of mortality (<1%) in zoster patients. |

#### Laboratory Diagnosis
In immunocompetent patients, diagnosis is highly clinical based on the characteristic dermatomal rash and prodromal pain. When laboratory confirmation is required (e.g., in immunocompromised patients or atypical presentations):

*   **[[Tzanck smear]]**: Microscopic examination of scrapings from the ulcer base (stained with Giemsa) reveals characteristic multinucleated giant cells and Cowdry type A inclusion bodies (intranuclear inclusions). *Note: This cannot differentiate VZV from Herpes Simplex Virus.*
*   **Direct immunofluorescence (DIF)**: Detects VZV-specific antigens using fluorescently tagged antibodies on vesicle scrapings.
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR)**: Amplifies VZV-specific DNA from vesicular fluid or cerebrospinal fluid. Highly sensitive and specific.
*   **Viral Culture**: Grown in human cell tissue culture; produces diffuse rounding and ballooning of infected cells. This is a slow process taking several days.

#### Treatment and Management
Antiviral therapy should be administered early to reduce the duration of the disease, alleviate acute pain, and halt the progression of lesions, though it does not prevent post-herpetic neuralgia.
*   **[[Acyclovir]]**: Administered orally, or intravenously for severe/disseminated cases.
*   **[[Valacyclovir]] and [[Famciclovir]]**: Oral base analogs that offer greater bioavailability and activity against VZV than acyclovir.
*   **Symptomatic Care**: Pain management medications for PHN; high-dose [[glucocorticoids]] are sometimes utilized for severe inflammation (though underlying immunosuppression must be considered).

#### Prevention
*   **Zoster vaccine**: A high-potency live-attenuated vaccine (e.g., Zostavax) is recommended for adults over the age of 50 to prevent the reactivation of the virus, significantly reducing the incidence of both shingles and subsequent post-herpetic neuralgia.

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
