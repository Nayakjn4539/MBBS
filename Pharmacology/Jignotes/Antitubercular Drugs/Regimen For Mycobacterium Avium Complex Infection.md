---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1049
---

# Regimen For Mycobacterium Avium Complex Infection

### Overview of Mycobacterium avium Complex (MAC) Infection

Mycobacterium avium complex (MAC) is a common opportunistic pathogen that causes disseminated and multifocal disease, primarily affecting immunocompromised individuals. 
*   **In [[HIV  AIDS|HIV/AIDS]] patients:** The disease typically develops when cell-mediated immunity is markedly depressed, specifically when the CD4 cell count drops below 50 cells/µL and the HIV-RNA load is high. It often co-exists with other opportunistic infections like Pneumocystis jirovecii pneumonia.
*   **In Non-HIV patients:** MAC infection generally causes a milder disease characterized by a chronic productive cough.

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic criteria, CD4 count thresholds, and step-by-step pharmacological management of MAC infections in HIV and non-HIV patients

### Key Drugs Effective Against MAC

Unlike standard [[Mycobacterium tuberculosis]], MAC organisms have varying susceptibility profiles. The following antimicrobial agents possess clinically useful activity against MAC:
*   **Macrolides:** [[Clarithromycin]] and [[Azithromycin]] (These are the most active and constitute the first-choice drugs).
*   **Rifamycins:** Rifabutin.
*   **Antitubercular agents:** [[Ethambutol]], [[Ethionamide]].
*   **[[Fluroquinolones|Fluoroquinolones]]:** [[Ciprofloxacin]], [[Ofloxacin]], [[Sparfloxacin]].
*   **[[Aminoglycosides]]:** [[Amikacin]].
*   **Leprostatics:** [[Clofazimine]].

> **Mnemonic for MAC Drugs:** **CARE** for **MAC**
> **C**larithromycin / **C**iprofloxacin / **C**lofazimine
> **A**zithromycin / **A**mikacin
> **R**ifabutin
> **E**thambutol / **E**thionamide

### Treatment Regimens for Active MAC Infection

The management of MAC requires a multidrug regimen to ensure microbial eradication and prevent the emergence of drug-resistant strains. Treatment is typically lifelong or maintained until sustained immune reconstitution is achieved via antiretroviral therapy (ART).

#### Preferred First-Line Regimen
The standard treatment backbone relies on a combination of a macrolide and ethambutol. 
*   **Clarithromycin** 500 mg twice a day **OR** **Azithromycin** 500 mg once daily.
*   **PLUS** **Ethambutol**. *(Note: The microbial kill of ethambutol against disseminated MAC is optimized by achieving a high Cmax/MIC ratio)*.
*   **Add-on therapy:** **Rifabutin** may be added to the regimen to enhance efficacy, particularly in severe or disseminated disease.

#### Combination Therapy for Severe/Disseminated Disease (e.g., in HIV Patients)
In severe, disseminated MAC infections, especially within the HIV-positive population, a more aggressive 4-drug regimen may be employed:
1.  Ciprofloxacin (1500 mg in two or three divided doses)
2.  Clarithromycin
3.  Rifabutin
4.  Amikacin

### Prophylaxis for MAC in High-Risk Patients

Prophylactic regimens have significantly decreased the incidence of MAC infections in highly susceptible populations. Prophylaxis is strongly recommended for HIV/AIDS patients whose Antiretroviral Drugs drops to <50 cells/µL.

| Prophylactic Drug | Dosing & Clinical Notes |
| :--- | :--- |
| **Azithromycin** | Preferred first-line agent. Offers high tissue/intracellular levels and a longer stay in the body. |
| **Clarithromycin** | Alternative first-line agent. Has lower MICs against MAC but requires more frequent dosing than azithromycin. |
| **Rifabutin** | Used as an alternative to macrolides for prophylaxis. Administered at 300 mg/day. |

### Important Pharmacological Considerations and Drug Interactions

*   **Rifabutin in HIV Patients:** Rifabutin acts as a [[cytochrome P450]] enzyme inducer. When it is used to treat MAC in an HIV patient receiving a protease inhibitor or a non-nucleoside reverse transcriptase inhibitor (NNRTI), its metabolism is altered. The dose of rifabutin must be carefully reduced to prevent toxicity, while ensuring the antiretroviral efficacy is not compromised.
*   **Toxicity profile:** Long-term use of these combination regimens requires monitoring for macrolide-induced gastrointestinal upset or hepatotoxicity, ethambutol-induced [[optic neuritis]], and rifabutin-induced [[Anterior Uveitis|uveitis]] or granulocytopenia.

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
