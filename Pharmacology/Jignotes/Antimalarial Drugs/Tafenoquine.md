---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1173
---

# Tafenoquine

### Overview of Tafenoquine

Tafenoquine is a newly developed 8-aminoquinoline derivative and an effective antimalarial drug. It was specifically designed to overcome the significant compliance issues associated with [[primaquine]] (which requires a 14-day regimen) by offering a single-dose radical cure for relapsing forms of [[malaria]].

> [!warning] Diagram Alert
> flowchart illustrating the life cycle of plasmodium species highlighting the specific stages targeted by tafenoquine, including sporozoites, hepatic hypnozoites, and gametocytes

### Spectrum of Activity and Mechanism

Tafenoquine possesses a broad spectrum of activity across multiple stages of the *[[Plasmodium]]* life cycle. 
*   **Primary Target:** It is highly active against dormant hypnozoites in the liver, preventing relapses of *Plasmodium vivax* and *Plasmodium ovale*.
*   **Other Targets:** It demonstrates clinically important activity against:
    *   Sporozoites 
    *   Primary liver stages
    *   Asexual blood stages (including chloroquine-resistant strains of *Plasmodium falciparum* and *Plasmodium vivax*)
    *   Gametocytes (rendering the patient non-infectious to mosquitoes)

*Note:* Although it acts against the asexual blood stages, the clearance of fever and parasitemia is relatively slow. Therefore, for acute acute malaria, tafenoquine must be administered concurrently with a rapidly acting blood schizontocide (such as [[chloroquine]] or an artemisinin-based combination therapy).

### Pharmacokinetics

The defining pharmacokinetic feature of tafenoquine is its exceptionally long duration of action, which makes single-dose administration possible.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Half-life (t½)** | Prolonged plasma half-life of 14–19 days (compared to 6–8 hours for primaquine). |
| **Absorption** | Greatly enhanced by food; administration with a high-calorie, high-fat meal increases bioavailability. |
| **Metabolism** | Little to no major systemic active metabolites; acts primarily as the parent drug. |
| **Excretion** | Extremely negligible renal elimination of the unchanged drug. |

### Clinical Indications and Dosing

Tafenoquine is FDA-approved for both the prevention of malaria and the radical cure of relapsing malaria. 

1.  **Radical Cure (Relapse Prevention)** 
    *   **Indication:** *Plasmodium vivax* or *Plasmodium ovale* malaria.
    *   **Dose:** A single dose of 300 mg.
    *   **Requirement:** Must be co-administered with an appropriate erythrocytic schizontocide to target the active blood infection.
2.  **Malaria Chemoprophylaxis**
    *   **Indication:** Prevention of malaria in individuals traveling to endemic areas (can be used for up to 6 months).
    *   **Dose:** Loading regimen of 200 mg daily for 3 days prior to travel, followed by a maintenance dose of 200 mg weekly thereafter.

### Adverse Effects

While generally well-tolerated, tafenoquine shares several toxicity profiles with its predecessor, primaquine. 

*   **Hematologic:** 
    *   [[Auto-immune hemolytic anemia|Hemolytic anemia]] (highly dose-dependent and strongly associated with [[glucose-6-phosphate dehydrogenase deficiency]]).
    *   [[Methemoglobinemia|Methemoglobinemia]] (requires strict monitoring in patients with NADH-dependent methemoglobin reductase deficiency).
*   **Gastrointestinal:** Nausea, vomiting, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and abdominal distress.
*   **Neurological & Psychiatric:** Headache, dizziness, [[motion sickness]], depression, anxiety, and abnormal dreams.
*   **Hepatic:** Elevated alanine aminotransferase (ALT) levels.
*   **Ophthalmologic:** Vortex keratopathy (corneal deposits have been reported, though they typically present without functional visual deficits or permanent retinal changes).

### Contraindications and Precautions

Strict adherence to safety guidelines is required before initiating tafenoquine therapy due to its long half-life—once administered, adverse effects cannot be quickly stopped by merely withdrawing the drug.

*   **G6PD Deficiency:** Absolute contraindication. Mandatory G6PD testing is required prior to administration to avoid severe hemolysis. 
    *   *Testing Rule:* Qualitative G6PD tests are sufficient for males, but females often require quantitative G6PD testing due to X-linked lyonization patterns.
*   **Psychiatric Illness:** Contraindicated in patients with a history of psychosis or current psychotic symptoms. If psychiatric symptoms emerge during prophylactic use, the drug must be withdrawn and evaluated.
*   **Allergy:** Contraindicated in individuals with known hypersensitivity to primaquine or other 8-aminoquinolines.
*   **Pregnancy & Lactation:** Currently, safety data is inadequate, and standard 8-aminoquinolines are generally avoided in pregnancy due to the unknown G6PD status of the fetus.

### Mnemonic for Tafenoquine

**TAFEN**
*   **T** - **T**argets hypnozoites (and prevents relapse)
*   **A** - **A**ssess for G6PD deficiency (High risk of hemolytic anemia)
*   **F** - **F**ourteen to nineteen days (very long plasma half-life)
*   **E** - **E**liminates the need for 14-day therapy (Single dose radical cure)
*   **N** - **N**europsychiatric contraindications (Avoid in psychosis)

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
