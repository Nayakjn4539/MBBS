---
status: pending
tags: []
subject: Dermatology
topic: Arthropod Bites
up: 100
---

# Reduviid Bugs

### Reduviid Bugs and American Trypanosomiasis

**Overview and Entomology**
The reduviid bug, commonly referred to as the kissing bug, assassin bug, or triatome bug, is a medically significant arthropod primarily known as the vector for [[Trypanosoma cruzi]], the causative agent of American trypanosomiasis (also known as [[Chagas disease]]). 

*   **Habitat:** These bugs typically infest thatch, cracks, and crevices. Infestation is heavily associated with poor housing conditions in endemic areas.
*   **Feeding Behavior:** They usually feed at night, preferentially biting at mucocutaneous junctions (such as the lips or eyes) of sleeping humans. 

> [!warning] Diagram Alert
> Illustration of a Reduviid bug feeding at a mucocutaneous junction, alongside a flowchart showing the transmission cycle of Trypanosoma cruzi via fecal inoculation

**Mechanism of Infection**
Unlike many vector-borne diseases where the pathogen is injected via saliva, the transmission of Trypanosoma cruzi occurs via the bug's feces.
1. The bug bites the host and simultaneously deposits infected feces on the skin.
2. The unsuspecting sleeping person rubs or scratches the feces into the fresh bite wound or adjacent mucous membranes, completing the inoculation process.

**Local Cutaneous Reactions**
Even in the absence of Trypanosoma cruzi transmission, the bite of a reduviid bug provokes a strong localized reaction:
*   **Bite Morphology:** The bite becomes extremely swollen and red, often mimicking bacterial [[cellulitis]].
*   **Systemic Allergy:** [[Anaphylaxis]] secondary to the bite has been reported.
*   **Chagoma:** An indurated, inflammatory nodule or ulceration that develops precisely at the site of inoculation.

### Clinical Phases of Chagas Disease

**1. Acute Phase**
The acute phase is generally a mild, self-limiting illness but presents with highly characteristic focal and systemic signs:
*   **Romana's sign:** A pathognomonic finding that occurs when the infected feces are rubbed into the eye. It presents as a unilateral, painless early bite palpebral edema (swelling of the eyelids) combined with [[conjunctivitis]] and a local chagoma.
*   **Systemic Symptoms:** [[Fever]], malaise, facial [[edema]], lower extremity edema, and generalized lymphadenopathy.
*   **Dermatologic Findings:** Disseminated nodules, morbilliform lesions, and urticarial lesions.

**2. Chronic Phase**
Occurring in 10% to 30% of infected persons years to decades after the initial bite, the chronic phase features severe visceral complications:
*   **Cardiac Complications:** [[Myocarditis]], [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]], thromboembolism, and cardiac failure.
*   **Gastrointestinal Complications:** Severe dilation of the GI tract leading to megaesophagus and megacolon.

### Related Species: The Wheel Bug
A related arthropod within the Reduviidae family is the wheel bug (Arilus cristatus).
*   **Clinical Significance:** It is widely distributed and known to deliver an extremely painful defensive bite.
*   **Disease Transmission:** Unlike the kissing bug, it is *not* known to carry or transmit disease.

### Summary Table: Acute vs. Chronic Chagas Disease

| Disease Phase | Timeline | Key Clinical Manifestations |
| :--- | :--- | :--- |
| **Acute Phase** | Days to weeks post-bite | Romana's sign, chagoma, fever, generalized lymphadenopathy, morbilliform lesions, urticarial lesions |
| **Chronic Phase** | Years to decades later (in 10–30% of patients) | Cardiac failure, myocarditis, arrhythmias, megaesophagus, megacolon |

### Mnemonic for Reduviid Bug Bites & Chagas Disease

Remember **CHAGAS**:
*   **C**ardiac complications (myocarditis, cardiac failure)
*   **H**ousing (infests thatch, cracks, poor housing)
*   **A**ssassin bug / Kissing bug (the vector)
*   **G**astrointestinal complications (megaesophagus, megacolon)
*   **A**t night (bites occur predominantly at night)
*   **S**ign of Romana (unilateral palpebral edema and conjunctivitis)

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
