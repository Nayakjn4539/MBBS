---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 169
---

# Rotavirus Vaccine

### Disease Burden and Virology

[[Acute Diarrhoeal Diseases|Rotavirus]] is a highly contagious RNA virus that represents a leading cause of severe, dehydrating acute gastroenteritis in infants and young children globally. 

*   **Global Prevalence:** The most common global serotype is G1P8. 
*   **Indian Prevalence:** The G9P11 serotype is predominantly isolated from symptomatic neonates in India.
*   **Morbidity and Mortality:** It is responsible for approximately 40% of hospitalization for diarrhea worldwide. India alone accounts for 23.2% of the global mortality due to rotavirus.
*   **Pathophysiology:** The infection typically causes reversible patchy villous atrophy with a loss of brush border enzymes. Clinically, it is often characterized by vomiting that precedes the onset of watery diarrhea.

> [!warning] Diagram Alert
> flowchart illustrating the pathophysiology of rotavirus induced diarrhea from villous atrophy to fluid loss

### Types of Rotavirus Vaccines

All available rotavirus vaccines are [[live attenuated vaccines]] administered via the oral route. Three primary vaccines are licensed and utilized:

| Feature | Rotarix (RV1) | RotaTeq (RV5) | Rotavac (116E) |
| :--- | :--- | :--- | :--- |
| **Strains Included** | Single strain (G1P8) | 5 strains | Single strain (G9P11) - Indian strain |
| **Preparation Form** | Lyophilized powder | Liquid | Liquid |
| **Volume per Dose** | 1 mL | 2 mL | 0.5 mL |
| **Storage Temperature** | 2–8°C | 2–8°C | 2–8°C |
| **Number of Doses** | 2 doses | 3 doses | 3 doses |
| **Schedule (Weeks)** | 10, 14 weeks | 6, 10, 14 weeks | 6, 10, 14 weeks |
| **Overall Efficacy** | 80–90% | 80–90% | Promising efficacy in India |

*Data supported by.*

*Mnemonic to remember doses for global vaccines:* **"1 needs 2, 5 needs 3"** (Rotarix RV1 requires 2 doses; RotaTeq RV5 requires 3 doses). 

### Immunization Schedule and Age Limits

The scheduling for the rotavirus vaccine is highly specific regarding age limits to minimize the risk of complications.

*   **[[National Immunization Schedule]] (NIS) & Indian Academy of Pediatrics (IAP):** Administered at 6, 10, and 14 weeks of age alongside the [[pentavalent vaccine]] and [[Poliomyelitis|oral polio vaccine]]. 
*   **Minimum Interval:** There must be a minimum interval of 4 weeks between doses.
*   **Maximum Age Limits:**
    *   *Maximum upper age limit for the 1st dose:* 14 weeks and 6 days.
    *   *Maximum age for any (last) dose:* 7 months and 6 days. (The WHO notes it is not recommended if >24 months old globally, but standard Indian clinical practice restricts past 7 months and 6 days).
*   **Simultaneous Administration:** The rotavirus vaccine can be given at any time in relation to any other live vaccines or killed vaccines. 

### Adverse Effects

The vaccines are generally safe, but monitoring for specific adverse events is necessary.

*   **Common Adverse Effects:** Vomiting (occurs in ~15% of cases), [[Epidemiology & control of acute diarrheal disease|diarrhea]], and mild [[fever]].
*   **Severe Adverse Effects:** There is a small, documented risk of [[acute intussusception]] (approximately 1 in 100,000 infants). However, the life-saving benefits of preventing severe dehydration far outweigh this risk, especially when the vaccine is administered within the strict age guidelines. 

### Special Clinical Scenarios and Guidelines

*   **Spitting or Regurgitation:** If an infant spits out or regurgitates the vaccine dose, there is **no need to repeat** the dose.
*   **Prematurity:** Preterm infants can safely receive the rotavirus vaccine provided their chronological age is at least 6 weeks and they are clinically stable.
*   **Immunocompromised Contacts:** Infants living in households with immunodeficient patients or pregnant women can safely be vaccinated. The risk of transmitting the vaccine virus to household contacts is very low.
*   **Unknown Vaccine History:** If the specific brand/type of the previously administered rotavirus vaccine is unknown for any given dose in the series (whether RV1 or RV5), it is recommended to complete a total of 3 doses to ensure maximum immunity.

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
