---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 628
---
# Congenital Syphilis

### Etiology and Transmission
**Congenital Syphilis** is a severe, often life-threatening infection seen in infants, caused by the transplacental transmission of the spirochete **[[Treponema pallidum]]** from an infected mother to her developing fetus. 
*   **Transmission Timing:** Can cross the placenta and infect the fetus *in utero*.
*   **Adverse Outcomes:** Infection during pregnancy can lead to spontaneous abortion, stillbirth, or the birth of an infant with congenital infection.

> [!warning] Diagram Alert
> Flowchart depicting the transplacental transmission of Treponema pallidum from mother to fetus and resulting pregnancy outcomes

---

### Clinical Manifestations
The clinical presentation of Congenital Syphilis is broadly divided into early and late stages based on the age of onset.

#### 1. Early Congenital Syphilis (< 2 years of age)
Infants in this stage are **highly infectious**. Symptoms and signs reflect active disseminated infection:
*   **Rhinitis**: Commonly referred to as **"snuffles"**; presents as a highly infectious purulent or blood-stained nasal discharge.
*   **Mucocutaneous lesions**: Diffuse rashes and shedding skin lesions that teem with spirochetes.
*   **Bone Changes**: Osteochondritis and periostitis leading to pain and pseudoparalysis.
*   **Hepatosplenomegaly**: Enlargement of the liver and spleen due to systemic spread.
*   **Lymphadenopathy**: Generalized swelling of the [[lymph nodes]].

#### 2. Late Congenital Syphilis (> 2 years of age)
Patients in this stage are **non-infectious**. Manifestations are the result of chronic inflammation and scarring:
*   **[[Interstitial keratitis]]**: Chronic inflammation of the corneal stroma leading to corneal scarring and potential blindness.
*   **Eighth-nerve deafness**: Sensorineural hearing loss due to involvement of the vestibulocochlear nerve.
*   **Bilateral knee effusions**: Painless swelling of the knees, classically termed **Clutton's joints**.

### Residual Stigmata
These are permanent physical deformities and developmental anomalies that remain as hallmarks of the disease:
*   **[[Congenital Syphilis|Hutchinson's teeth]]**: Malformed, widely spaced, and notched central incisors.
*   **Mulberry molars**: First molars with multiple poorly developed cusps resembling a mulberry.
*   **Saddle nose**: Depressed nasal bridge due to the destruction of nasal cartilage from early rhinitis.
*   **Saber shins**: Anterior bowing and thickening of the tibia.

> **Mnemonic for Late Congenital Syphilis / Residual Stigmata:**
> Remember the acronym **SHINS**:
> **S** - **Saddle nose**
> **H** - **Hutchinson's teeth** (and hearing loss / **Eighth-nerve deafness**)
> **I** - **Interstitial keratitis**
> **N** - **Neurological deficits**
> **S** - **Saber shins**

*(Note: **[[Keratitis#Hutchinson's Triad|Hutchinson's triad]]** classically consists of: 1. Hutchinson's teeth, 2. Interstitial keratitis, 3. Eighth-nerve deafness)*

> [!warning] Diagram Alert
> Illustration showing the classic facial and skeletal deformities of late congenital syphilis: Saddle nose, Hutchinson's teeth, Mulberry molars, and Saber shins

---

### Laboratory Diagnosis

#### 1. Definitive Diagnosis
Confirmed by the direct microscopic visualization of the organism:
*   **Method:** **Dark Ground Microscopy** (DGM).
*   **Specimens Used:** **[[The Umbilical Cord|Umbilical cord]]**, **placenta**, **nasal discharge** (snuffles), or **skin lesion material**.
*   **Finding:** Slender, flexible, spirally coiled bacilli exhibiting characteristic corkscrew motility.

#### 2. Presumptive Diagnosis
Based on maternal history and serological tests:
*   Any infant born to a mother who had untreated or inadequately treated **[[syphilis]]** at the time of delivery.
*   Detection of specific antitreponemal antibodies via tests like Fluorescent treponemal antibody absorption (FTA-ABS) or Treponema pallidum particle agglutination (TPPA). 
*   Non-treponemal tests (like VDRL test or RPR) evaluating infant serum compared to maternal titers.

#### 3. Molecular Methods
*   **[[Molecular Diagnostics|Polymerase chain reaction]]** (PCR) is highly sensitive and specific for detecting *T. pallidum* DNA in neonatal [[cerebrospinal fluid]] (CSF) or blood, proving extremely valuable for confirming congenital and neurosyphilis.

---

### Treatment
*   **Drug of Choice:** **[[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]]** remains the standard, highly effective antimicrobial agent. It can pass the inflamed blood-brain barrier to clear the infection. 
*   Aggressive and prompt treatment is critical to prevent severe irreversible tissue damage and late-stage stigmata. 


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
