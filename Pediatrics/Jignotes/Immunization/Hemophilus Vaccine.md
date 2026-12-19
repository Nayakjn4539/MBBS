---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 167
---

# Hemophilus Vaccine

### Haemophilus influenzae type b (Hib) Vaccine

**Overview and Rationale**
[[Haemophilus influenzae]] is a gram-negative, pleomorphic coccobacillus. Serotype B is the most common and virulent strain responsible for severe invasive childhood diseases, including pyogenic meningitis, [[acute epiglottitis]], [[pneumonia]], [[septic arthritis]], and osteomyelitis. The introduction and widespread use of the Hib vaccine has drastically reduced the incidence of these life-threatening infections worldwide.

> [!warning] Diagram Alert
> Flowchart demonstrating the difference in immune response between unconjugated polysaccharide antigens and protein-conjugated antigens in children under 2 years of age

**Vaccine Type and Immunology**
*   **Type:** It is a conjugate capsular polysaccharide vaccine.
*   **Mechanism:** Polysaccharide antigens alone are T-cell independent and exhibit poor immunogenicity in infants and children less than 2 years of age. 
*   **Conjugation:** To overcome this, the Hib polysaccharide is conjugated (bound) to a protein carrier (such as tetanus toxoid or diphtheria toxoid). This conjugation converts it into a T-cell dependent antigen, successfully triggering a robust immunological memory and a strong antibody response even in young infants.

**Dosage, Route, and Administration**
*   **Dose:** 0.5 mL per dose.
*   **Route:** Intramuscular injection (IM), typically administered in the anterolateral aspect of the thigh in infants.
*   **Storage:** Requires strict cold chain maintenance between 2°C to 8°C.
*   **Efficacy:** Highly effective, with an efficacy rate of approximately 97%. 

**Immunization Schedule**
The vaccine is incorporated into routine immunization programs, usually as a part of combination vaccines to reduce the number of injections. 
*   **Primary Series:** Administered at 6, 10, and 14 weeks of age. 
*   **Booster Dose:** A booster is administered between 15 to 18 months of age (or at least 6 months after the last primary dose).

**Available Preparations (Combination Vaccines)**
The Hib vaccine is rarely given as a standalone injection today; it is almost exclusively given in combinations:
*   **[[Pentavalent vaccine]]:** Contains DTwP + [[Hepatitis B vaccine]] + Hib.
*   **Hexavalent vaccine:** Contains DTaP + [[Poliomyelitis vaccine|Inactivated Polio Vaccine]] (IPV) + Hepatitis B + Hib.
*   *Other combinations:* DTaP + IPV + Hib.

> **Mnemonic for Pentavalent Vaccine components:** 
> **"P-D-T-Hep-Hib"**
> **P**ertussis
> **D**iphtheria
> **T**etanus
> **Hep**atitis B
> **Hib** (Haemophilus influenzae type b)

**Special Indications and High-Risk Groups**
While routinely given to all healthy infants, the Hib vaccine is critically important for specific high-risk pediatric populations.
*   **Asplenia and Splenic Dysfunction:** Children with absent or dysfunctional spleens (e.g., [[sickle cell disease]]) are at an extremely high risk of overwhelming infection by encapsulated organisms. The Hib vaccine is strongly indicated for these patients.

**Clinical Impact and Efficacy**
*   The implementation of routine Hib immunization has remarkably altered the epidemiology of pediatric respiratory and neurological infections. 
*   Cases of acute epiglottitis (supraglottitis) have seen a massive decline.
*   It has significantly decreased the incidence of Hemophilus meningitis, thereby concurrently decreasing post-meningitic sequelae such as [[sensorineural hearing loss]], developmental retardation, and [[hydrocephalus]].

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
