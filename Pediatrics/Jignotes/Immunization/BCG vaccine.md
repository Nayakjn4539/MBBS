---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 162
---

# BCG vaccine

### General Aspects of the BCG Vaccine

The BCG vaccine stands for [[BCG vaccine|Bacille Calmette-Guérin]] and is a fundamental component of the [[National Immunization Schedule]]. It provides protection primarily against severe and disseminated forms of [[tuberculosis]]. 

| Feature | Characteristics |
| :--- | :--- |
| **Vaccine Type** | Live-attenuated vaccine. |
| **Strain Used** | Danish 1331 strain (derived from a bovine strain). |
| **Content** | 0.1–0.4 million bacilli per dose. |
| **Physical Form** | Freeze-dried multidose powder. |
| **Packaging** | Supplied in brown vials because it is highly light-sensitive. |

### Dosage, Route, and Administration

*   **Schedule:** Administered at birth as a single dose, or at the first contact, given as early as possible before 5 years of age.
*   **Dose Volume:** 0.1 mL. The dose volume remains exactly the same for all age groups.
*   **Route of Administration:** Intradermal (ID). 
*   **Site of Injection:** Left upper arm, specifically at the deltoid insertion.
*   **Diluent:** It must be reconstituted exclusively with lyophilized normal saline (NS). It should never be reconstituted with diluted water.
*   **Storage and Handling:** Stored strictly at temperatures between 2–8°C (maintaining the cold chain). Once reconstituted, the vial must be discarded after 4 hours.

> **Mnemonic for BCG Administration:** 
> Remember **"ABCD"**
> **A** – **A**t birth (Timing)
> **B** – **B**ovine strain (Danish 1331) / **B**rown vial (light sensitive)
> **C** – **C**old storage (2–8°C) / **C**rosses out severe TB
> **D** – **D**eltoid insertion (Left) / **D**ermal (Intra**dermal** route) / **D**iscard after 4 hours

### Injection Site Reaction and Evolution

The formation of a 5 mm wheal immediately upon injection indicates that the intradermal injection was successful. Mothers should be counseled that a small ulcer will naturally occur and they should leave it uncovered or apply only a dry dressing. 

The typical reaction sequence at the BCG site follows a specific timeline:
1.  **Immediate:** 5 mm wheal appears.
2.  **Few days:** No visible changes.
3.  **2–3 weeks:** A papule develops.
4.  **5–6 weeks:** The papule increases in size to 4–8 mm.
5.  **6–12 weeks:** The lesion undergoes ulceration and ultimately heals, leaving a characteristic permanent scar.

> [!warning] Diagram Alert
> flowchart showing the timeline of the typical local reaction at the bcg injection site from initial wheal to final scar

### Efficacy and Protection

*   **Overall Efficacy:** Ranges broadly from 0–80%.
*   **Severe TB:** It is highly effective at controlling the hematogenous spread of the bacteria, yielding up to 80% protection against severe complications like [[miliary tuberculosis]] and [[tuberculous meningitis]].
*   **Pulmonary TB:** Efficacy varies greatly, from 8–80%.
*   **Leprosy:** A single dose also provides approximately 50% protection against [[leprosy]].

### Side Effects and Complications

*   **Common Side Effect:** Axillary lymphadenitis (also referred to as BCGosis). These lymph node enlargements typically regress on their own. The recommended management is "masterly inactivity" without the need for antituberculous therapy. If an abscess forms, it can be managed with aspiration or incision and drainage.
*   **Severe Complication:** Disseminated tuberculosis may occur, but this is almost exclusively seen in an immunocompromised host.

### Contraindications

The vaccine should be strictly avoided in the following scenarios:
*   Presence of [[cellular immunodeficiency]], hypogammaglobulinemia, or [[severe combined immunodeficiency]].
*   Children formally known to have [[AIDS]]. 
*   It should not be co-administered simultaneously with the measles vaccine or MMR vaccine.

### Special Remarks and Additional Uses

*   **HIV Exposure:** The vaccine *should* be given to babies of HIV-positive mothers at birth, provided the baby is not known to be symptomatic or formally diagnosed with AIDS.
*   **Tuberculin Skin Testing:** Administration of the BCG vaccine leads to [[Tuberculosis\|Mantoux test]] positivity, which typically develops within 6–8 weeks post-vaccination.
*   **Alternative Uses:** Beyond tuberculosis prevention, the BCG strain is used therapeutically for bladder cancer, leprosy, and infections caused by Mycobacterium avium intracellulare.
*   **Future Developments:** Ongoing research is focusing on the development of rBCG (recombinant modified BCG) for improved immunity and safety profiles.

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
