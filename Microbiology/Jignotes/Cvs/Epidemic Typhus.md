---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 485
---

# Epidemic Typhus

**Etiology and Agent**

- **Causative Agent:** `Rickettsia prowazekii
- **Family:** Typhus group of [[Rickettsiae]]
- **Nature:** Small, obligate intracellular [[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]] (stain poorly with standard Gram stain).

**Vector and Transmission**

- **Vector:** `Pediculus humanus corporis (the `human body louse).
- **Reservoir:** Humans are the only natural reservoir (with the exception of a sporadic sylvatic cycle involving flying squirrels in parts of the USA). It is typically _not_ considered a `zoonosis.
- **Mode of Transmission:**
  1.  **Autoinoculation (Most common):** The louse excretes the `pathogen in its feces while taking a [[blood meal]]. The `bite is severely itchy, and scratching or rubbing facilitates the inoculation of infected louse feces into the `bite wound or abraded skin.
  2.  **Inhalation:** Rarely transmitted via inhalation of dried infective `louse feces` (e.g., in laboratories or via bioterrorism).

> [!warning] Diagram Alert
> Flowchart illustrating the transmission cycle of Epidemic Typhus: Human -> Body Louse takes blood meal -> Louse excretes feces on new host -> Host scratches bite wound -> Autoinoculation of Rickettsia prowazekii

**Epidemiology and Risk Factors**

- Typically occurs in large epidemics under conditions of crowding, poor sanitation, and displacement (e.g., refugee camps, `prisons, and military encampments).
- The name _"typhus"_ derives from the Greek word _typhos_ (meaning "stupor" or "smoky"), reflecting the altered mental state of infected patients.

### Pathogenesis

1.  **Target Cells:** `Rickettsia prowazekii` primarily parasitizes the [[Mechanisms maintining Fluidity of Blood|endothelial cells]] lining the `capillaries and small [[blood vessels]].
2.  **Intracellular Multiplication:** The organisms multiply strictly within the [[cytoplasm]] of the `host cell until the cell eventually bursts and dies.
3.  **Vascular Damage:** Cellular destruction leads to [[vasculitis]], focal `thrombi formation, and `microhemorrhages.
4.  **Systemic Effects:** The resulting hemodynamic disturbances and `tissue infarction create the widespread clinical symptoms of the illness.

### Clinical Manifestations

Following an incubation period of 1 to 2 weeks (average 8 days), the disease presents with an abrupt onset:

- **Constitutional Symptoms:** High [[fever]], `chills, severe `headache, severe `myalgia (muscle pain), and significant prostration.
- **Neurological Signs:** `Stupor, `hallucinations, and `mental confusion are hallmark features of severe infection.
- **Characteristic Rash:**
  - Appears around the **5th day** of illness.
  - Starts as a `macular rash on the **upper trunk**.
  - Spreads **centrifugally** (outward) to the extremities.
  - _Key Feature:_ It classically **spares the face, palms, and soles**.

### Complications

If left untreated, mortality can reach up to 30%. Severe complications include:

- [[Myocarditis]]
- Central nervous system dysfunction (e.g., [[coma]])
- [[Acute renal failure]]
- `Interstitial pneumonitis

### Brill-Zinsser Disease (Recrudescent Typhus)

- **Definition:** A mild, delayed relapse of `Epidemic typhus that can occur years or even decades after the primary infection.
- **Mechanism:** `Rickettsia prowazekii` remains dormant in the `reticuloendothelial system (e.g., [[lymph nodes]], [[spleen]]) and reactivates during periods of waning `immunity.
- **Clinical Features:** Similar to the primary disease but milder, shorter in duration, and the `rash is often faint or entirely absent.
- **Epidemiological Significance:** Patients with [[Brill-Zinsser disease]] can serve as a new reservoir to initiate future `typhus epidemics if the `human body louse` is present in the environment.

### Laboratory Diagnosis

| Diagnostic Method       | Characteristics / Findings                                                                                                                                                     |
| :---------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Microscopy**          | Not useful. Organisms are too small and stain poorly with standard dyes.                                                                                                       |
| **Culture**             | Non-cultivable on cell-free artificial media. Requires `cell lines, `embryoniated eggs, or animal inoculation (hazardous, restricted to BSL-3 labs).                           |
| **Weil-Felix Test**     | Non-specific agglutination test. **Strongly positive** for `Proteus OX-19 antigen. (Note: Negative or weakly positive in Brill-Zinsser disease).                           |
| **Specific Serology**   | `Indirect immunofluorescence assay (IFA) and [[Enzyme-Linked Immunosorbent Assay\|ELISA]] are the modalities of choice to detect specific `IgM antibodies and `IgG antibodies. |
| **Molecular Diagnosis** | [[Molecular Diagnostics\|Polymerase chain reaction]] (PCR) targeting rickettsial genes in blood or tissue biopsy.                                                              |

### Treatment and Prevention

- **Drug of Choice (DOC):** [[Doxycycline]]. It is highly effective and leads to rapid defervescence.
- **Alternative:** [[Chloramphenicol]].
- **Prevention:**
  - Improvement of hygiene and living conditions.
  - **Delousing measures:** Application of [[insecticides]] to clothing and bedding.
  - **Vaccine:** A formalin-killed `vaccine has been used historically for high-risk populations (e.g., military) but is not widely available for general use.

> **Mnemonic for Epidemic Typhus Profile:**
> **"PROwazekii makes you POoR & spreads from the CORe"**
>
> - **PRO**wazekii: `Rickettsia prowazekii`
> - **POoR**: Associated with poor hygiene, crowding, and `body lice.
> - **CORe**: Rash starts on the trunk (core) and spreads centrifugally (sparing palms/soles).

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
