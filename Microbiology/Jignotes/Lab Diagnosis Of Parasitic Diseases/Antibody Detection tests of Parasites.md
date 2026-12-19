---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Parasitic Diseases
up: 272
---

# Antibody Detection tests of Parasites

### Indications for Antibody Detection
Antibody detection (serology) is a vital component of immunodiagnostic methods used in the laboratory diagnosis of parasitic infections. These tests detect parasite specific antibodies in the patient's serum and are primarily utilized when direct [[Carcinoma of Oral Cavity and Tongue#Microscopy|microscopy]] or culture is inadequate.

*   **Deep-Seated Infections:** Essential for diagnosing infections located in internal organs where biopsies or aspirates are risky or difficult to obtain (e.g., Hydatid cyst, [[Neurocysticercosis]], [[Toxoplasmosis]], [[Amoebic liver abscess]]).
*   **Low Parasitic Load:** Useful during chronic stages of disease or when parasites are absent from easily accessible samples (feces, blood, or urine).
*   **Seroepidemiology:** Employed extensively for large-scale epidemiological surveys to determine the prevalence of a parasitic disease in a community.
*   **Screening:** Used for screening blood donors to prevent transfusion-transmitted parasitic infections (e.g., [[Malaria]], [[Chagas Disease|Chagas' disease]]).

### Sources of Antigens
To detect antibodies, laboratories utilize various parasitic antigens:
*   **Crude antigens**: Extracted from cultured parasites, animal inoculation, or natural human infections.
*   **Recombinant antigens**: Synthesized via genetic engineering to improve specificity.
*   **Synthetic antigens**: Specifically designed peptide fragments.
*   **Cross-reacting antigens**: Derived from related parasites or bacteria when the specific parasite is difficult to cultivate.

### Limitations of Antibody Assays
While highly sensitive, antibody assays have significant drawbacks in clinical practice:
*   **Inability to Distinguish Active from Past Infection:** [[IgG]] (IgG) antibodies persist for years (or life) even after successful treatment and parasite clearance. 
*   **Low Specificity (False Positives):** Crude antigens often lead to cross-reactivity with antibodies from unrelated parasitic or bacterial infections.
*   **Immunocompromised Patients:** Antibodies may be absent or present in very low titers in patients with [[Acquired Immunodeficiency Syndrome]] ([[AIDS]]) or other immunosuppressive states.

*Note: Detection of [[IgM]] (IgM) antibodies is an exception, as their presence accurately indicates a recent or acute infection.*

**Mnemonic:** Remember the limitations of antibody testing with **"CROSS"**:
*   **C**ross-reactivity causes false positives
*   **R**emains positive after cure (IgG)
*   **O**nset delay (takes time for antibodies to develop)
*   **S**uppressed immune systems give false negatives
*   **S**tatus of infection (acute vs. chronic) is unclear without IgM

### Common Modalities Used
*   **[[Enzyme-linked immunosorbent assay]] (ELISA)**
*   **Indirect fluorescent antibody test (IFA)**
*   **Indirect hemagglutination test (IHA)**
*   **Complement fixation test (CFT)**
*   **Rapid immunochromatographic tests (ICT)**: Dipstick formats for point-of-care testing.
*   **Enzyme-linked immunotransfer blot (EITB) / Western blot**: Highly specific; used primarily as a confirmatory test.

> [!warning] Diagram Alert
> Flowchart depicting the steps of Western blot (EITB) for parasitic antibody detection: PAGE separation of parasitic antigens -> blotting onto nitrocellulose membrane -> addition of patient serum -> addition of enzyme-labeled secondary antibody -> color development.

### Disease-Specific Antibody Detection Tests

| Parasitic Disease | Causative Agent | Specific Antigens / Tests Used | Comments |
| :--- | :--- | :--- | :--- |
| **[[Visceral Leishmaniasis]]** | *[[Leishmania donovani]]* | rk39 antigen (Leishmania infantum recombinant kinesin 39) | Highly sensitive (98%) and specific (90%) via ICT / dipstick or ELISA. |
| **Toxoplasmosis** | *[[Toxoplasma gondii]]* | Sabin-Feldman dye test, ELISA, IFA | Sabin-Feldman dye test is the gold standard but requires live tachyzoites. IgM detection is crucial for congenital infections. |
| **Neurocysticercosis** | *[[Taenia solium]]* | Lentil lectin purified seven glycoprotein (LL-Gp) via Western blot | Sensitivity is 98% (when >3 cysticerci are in the CNS) with nearly 100% specificity. |
| **Hydatid disease** (Cystic) | *[[Echinococcus granulosus]]* | Antibody against antigen B fragment via Western blot | Produces an 8-12kDa band. Sensitivity (92%), Specificity (100%). Crude cyst fluid antigens are also used but show variable sensitivity (60–90%). |
| **Alveolar hydatid disease** | *[[Echinococcus multilocularis]]* | Em-18 antigenic fragment via Western blot | Sensitivity (97%), Specificity (100%). Does not cross-react with *E. granulosus*. |
| **[[Schistosomiasis]]** | *[[Schistosoma haematobium]]* | HAMA-FAST-ELISA, HAMA-EITB | Uses adult worm microsomal antigen (HAMA). Excellent for seroepidemiology and confirming diagnosis. |
| **Chagas' disease** | *[[Trypanosoma cruzi]]* | Peptide antigenic fragments via Western blot, Guerreiro Machado test (CFT) | Highly specific. Used to confirm the diagnosis in chronic stages. |
| **Amoebic liver abscess** | *[[Entamoeba histolytica]]* | Crude or recombinant antigens via ELISA, IHA, IFA | Antibodies are present in >85% of cases; highly useful as stool microscopy is typically negative in extraintestinal amoebiasis. |
| **Paragonimiasis** | *[[Paragonimus westermani]]* | Purified adult excretory-secretory antigen | High sensitivity, especially when testing [[pleural fluid]] rather than serum. |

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
