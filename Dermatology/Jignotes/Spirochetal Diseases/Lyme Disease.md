---
status: pending
tags: []
subject: Dermatology
topic: Spirochetal Diseases
up: 107
---

# Lyme Disease

### Etiology and Pathogenesis

`Lyme disease is a multisystem infection caused by `spirochetes of the `Borrelia burgdorferi sensu lato species complex.

**Strains and Geographic Variations**

- `Borrelia burgdorferi sensu stricto: The primary causative agent of the disease in the United States.
- `Borrelia garinii: Endemic in Europe; recognized as the principal agent of `Lyme neuroborreliosis.
- `Borrelia afzelii: Endemic in Europe; strongly associated with cutaneous manifestations including [[acrodermatitis chronica atrophicans]], [[lymphocytoma cutis]], and occasionally [[Localized Scleroderma|morphea]] or `lichen sclerosus et atrophicus.

**Vectors**
The disease is transmitted to humans by hard ticks belonging to the `Ixodidae family. To successfully transmit the infection in the United States, the tick typically must remain attached to the host for more than 24 hours.

- **USA:** `Ixodes scapularis (East Coast) and `Ixodes pacificus (West Coast).
- **Europe:** `Ixodes ricinus and `Ixodes persulcatus.
- **Asia:** Ixodes ovatus and `Ixodes persulcatus`.

### Clinical Features

**Early Localized Disease**

- **Hallmark Lesion:** Erythema migrans is the most characteristic finding, though only about 50% of patients recall a preceding tick bite.
- **Onset:** The lesion appears between 3 and 32 days (median 7 days) following the bite.
- **Morphology:** Begins as a small red `macule or `papule at the bite site that gradually expands. The advancing border is usually slightly raised, warm, red to bluish-red, and completely free of scale.
- **Pattern:** In classic presentations, the center clears to leave a ring of peripheral `erythema ("bull's-eye" or "target" lesion). However, US lesions are often homogeneous or retain central redness, while European lesions more commonly exhibit the large annular variety. The central area may occasionally become indurated, vesicular, or necrotic.
- **Size and Symptoms:** Lesions grow to a median diameter of 15 cm (range 3–68 cm). They are accompanied by a burning sensation in half of the patients, but are rarely painful or pruritic. Localized [[Alopecia Areata|alopecia]] may occur at the site.
- **Distribution:** Most frequently involves the legs, groins, and axillae. Adults predominantly show lower extremity involvement, whereas children are more likely to manifest lesions on the trunk.

**Late and Disseminated Manifestations**

- **Neurologic:** More prominent in Europe, Bannwarth syndrome is characterized by focal, severe radicular pain, lymphocytic meningitis, and cranial nerve paralysis.
- **Cutaneous:** Late-stage skin findings (primarily seen with European strains) include `acrodermatitis chronica atrophicans` and `lymphocytoma cutis`.

> [!warning] Diagram Alert
> flowchart showing the progression of lyme disease from initial tick bite to early localized erythema migrans to disseminated and late systemic manifestations

### Diagnosis

The clinical presentation of `erythema migrans` remains the most sensitive indicator of early infection, as serological testing is often negative during the initial weeks.

**Serological Testing (Two-Tiered Approach)**

1.  **Screening:** [[Enzyme-linked immunosorbent assay]] (ELISA), which has an 89% sensitivity and 72% specificity.
2.  **Confirmation:** `Western blot. A positive test requires 2 of 3 antigenic bands for [[IgM]] and 5 of 10 antigenic bands for [[IgG]].
    _Note on Seroconversion:_ Only 27% of patients test positive within the first 7 days of symptoms. Positivity increases to 41% between 7–14 days and reaches 88% after more than 2 weeks.

**Other Diagnostic Considerations**

- Venereal Disease Research Laboratory test ([[Syphilis|VDRL]]) is negative (useful for differentiating from syphilis).
- [[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]) and culture are highly specific but lack sensitivity and are not widely accessible.

**Histopathology**

- Skin biopsies demonstrate a superficial and deep perivascular and interstitial mixed-cell infiltrate composed of [[lymphocytes]], `plasma cells, and [[Neutrophil Structure and Function|eosinophils]] (especially prominent in the center of the lesion).
- [[Bartonella Henselae|Warthin-Starry stain]] may successfully highlight `spirochetes` in the upper dermis.

### Treatment and Management

| Patient Population / Disease Stage        | Drug of Choice                                                                                                                        | Dosage / Duration              |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| Adults (Early localized)                  | [[Doxycycline]]                                                                                                                       | 100 mg twice daily for 3 weeks |
| Adults (Alternative)                      | [[Amoxicillin]]                                                                                                                       | 500 mg daily for 21 days       |
| Children < 9 years of age                 | `Amoxicillin`                                                                                                                         | 20 mg/kg/day in divided doses  |
| Pregnant Women (Localized)                | `Amoxicillin`                                                                                                                         | Standard dosing                |
| Pregnant / Immunodeficient (Disseminated) | [[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin G]] or Ceftriaxone | Parenteral administration      |
| Carditis / Neurologic / Arthritic         | `Ceftriaxone`                                                                                                                         | Aggressive parenteral regimens |

_Note: `Doxycycline` is also highly effective against co-infections like `Ehrlichia, whereas β-lactams are not._

### Prevention and Prophylaxis

- **Environmental Measures:** Tick control strategies including deer fencing, removal of leaf debris, and targeted `acaricide applications.
- **Personal Avoidance:** Prompt inspection for ticks after outdoor activities.
- **Prophylactic Therapy:** A single 200-mg dose of `doxycycline` provides 87% effectiveness in preventing the disease when administered after a known bite from a partially engorged `Ixodes scapularis` tick in a high-incidence geographic area.

> **Mnemonic for _Borrelia_ Strains and their specific European/US features:**
> Remember the letters **B-G-A**:
>
> - **B**urgdorferi -> **B**asic USA disease (`erythema migrans` and arthritis).
> - **G**arinii -> **G**anglia / Neurolo**G**ic (causes `Bannwarth syndrome` in Europe).
> - **A**fzelii -> **A**trophicans (causes `acrodermatitis chronica atrophicans` in Europe).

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
