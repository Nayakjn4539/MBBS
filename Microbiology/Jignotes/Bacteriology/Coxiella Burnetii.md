---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 145
---

# Coxiella Burnetii

#### General Characteristics and Morphology

- **Classification:** Coxiella burnetii is a small, highly pleomorphic gram-negative coccobacillus. Historically, it was classified along with the [[Rickettsiae]] family, but it is genetically and physiologically distinct.
- **Intracellular Nature:** It is an obligate intracellular parasite that must ==grow inside living host cells==.
- **Environmental Resistance:** Unlike typical rickettsial organisms, it is extremely resistant to heat, drying, and many common disinfectants. It can persist in the outside environment (like soil and dust) for months to years. ^7e6fd3

> [!warning] Diagram Alert
> life cycle and transmission of coxiella burnetii showing animal reservoirs like cattle and sheep and aerosol transmission to human host

#### Pathogenesis and Virulence Factors

The pathogenesis of Coxiella burnetii is uniquely adapted to evade host immune defenses and thrive in hostile intracellular environments.

- **Target Cells:** The bacteria primarily infect and multiply within host [[macrophages]].
- **Intracellular Survival:** Once phagocytosed, it resides in cytoplasmic vacuoles (specifically phagolysosomes).
- **Acidophilic Nature:** The <font color="#ff0000">organism is uniquely stimulated by the low pH of the phagolysosome</font>, which actually promotes its replication.
- **Immune Evasion:** It resists host degradative enzymes and oxidative bursts by producing [[superoxide dismutase]] and inhibiting the final steps of phagosome maturation (e.g., cathepsin fusion).

#### Epidemiology and Transmission

- **Disease:** It is the causative agent of [[Q fever]] (Query fever), a worldwide zoonosis.
- **Reservoirs:** The primary reservoirs are livestock such as cattle, sheep, and goats, but it can also be found in domestic pets and wild mammals.
- **Shedding:** Infected animals are often asymptomatic but shed massive amounts of the organism in placental tissues (especially during birthing/abortion), [[milk]], urine, and feces.
- **Modes of Transmission to Humans:**
  1.  **Inhalation (Most Common):** Breathing in infected dust or aerosols from contaminated barnyards, slaughterhouses, or birthing environments.
  2.  **Ingestion:** Consuming unpasteurized milk or dairy products from infected animals.
  3.  **Tick Bites:** [[Ticks]] act as vectors among animal populations but are rarely the source of human transmission.
  4.  **Direct Contact:** Entering through mucous membranes or skin abrasions.

#### Clinical Manifestations: Q Fever

The incubation period typically ranges from **3 to 30 days**. The disease can be acute or chronic.

- **Acute Q Fever:**
  - Presents as an acute flu-like illness with sudden onset of [[fever]], chills, severe headache, myalgia, and sweats.
  - **Respiratory:** Non-productive cough and interstitial pneumonia (atypical pneumonia).
  - **Hepatic:** Hepatitis with elevated liver transaminases and [[Chronic Liver Disease|hepatomegaly]].
  - _Note:_ Unlike other rickettsial diseases, there is typically **no rash**.
- **Chronic Q Fever:**
  - A severe complication that usually occurs months to years after the initial infection, predominantly in patients with pre-existing [[valvular heart disease]] or [[immunosuppression]].
  - Most commonly presents as culture-negative endocarditis.
  - Can also cause [[myocarditis]] and [[pericarditis]].

#### Laboratory Diagnosis

Because Coxiella burnetii is highly infectious and difficult to culture, conventional bacterial cultures are not routinely performed.

- **Serology (Antibody Detection):** The mainstay of diagnosis. Indirect immunofluorescence assay (IFA) and [[enzyme-linked immunosorbent assay]] (ELISA) are used to detect antibodies.
- **Weil-Felix Test:** Consistently **negative** (an important distinguishing factor from other rickettsial infections).
- **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]) on whole blood, tissue biopsies, or serum provides rapid and specific detection.
- **Microscopy:** Gram stain is unhelpful as it stains poorly. Specialized stains like Giemsa stain or Gimenez stain may be used on tissue biopsies.

#### Treatment and Prevention

- **Drug of Choice:** [[Doxycycline]] is the first-line treatment for both acute and chronic infections.
- **Alternative:** [[Fluroquinolones|Fluoroquinolones]] or a combination of Doxycycline and Hydroxychloroquine (especially for chronic Q fever/endocarditis).
- **Prevention:**
  - Proper pasteurization of milk and dairy products.
  - Use of a killed vaccine for individuals in high-risk occupations (e.g., veterinarians, abattoir workers, ranchers).
  - Proper disposal of animal placentas and birth products.

---

### Mnemonic for Q Fever Features

**"Q FEVER"**

- **Q** - **Q**uery fever
- **F** - **F**lu-like symptoms (and fever)
- **E** - **E**ndocarditis (culture-negative, seen in chronic phase)
- **V** - **V**acuoled growth (multiplies inside macrophage phagolysosomes)
- **E** - **E**rythema absent (No rash)
- **R** - **R**espiratory tract transmission (Inhaled aerosols from Ruminants)

---

### Table: Differentiating Coxiella burnetii from Classical Rickettsia Species

| Feature                     | Coxiella burnetii                            | Classical Rickettsia species                |
| :-------------------------- | :--------------------------------------------- | :------------------------------------------- |
| **Primary Transmission**    | Inhalation of aerosols                       | Arthropod bites (ticks, lice, fleas)        |
| **Target Host Cell**        | Macrophages                                  | Endothelial cells                           |
| **Intracellular Location**  | Inside phagolysosomes (cytoplasmic vacuoles) | Free in the [[cytoplasm]] or [[nucleus]]     |
| **Characteristic Rash**     | Absent                                         | Present (usually maculopapular or petechial) |
| **Weil-Felix Reaction**     | Negative                                       | Positive                                     |
| **Environmental Stability** | Highly resistant (survives heat and drying)    | Highly labile (dies quickly outside host)    |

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
