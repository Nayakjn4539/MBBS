---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 170
---

# HPV vaccine

### Disease Burden and Rationale for [[HPV vaccine\|HPV Vaccination]]
* [[Human Papilloma Virus|Human papillomavirus]] (HPV) is an important etiological agent for [[Carcinoma of Cervix|cervical cancer]] in women and has been implicated in other anogenital cancers.
* The virus is also responsible for causing [[genital warts]].
* **Morbidity and Mortality:**
  * **Serotypes 16 and 18:** These high-risk strains are responsible for 70% of cervical cancers in women and 70% of anal cancers and genital cancers in men. 
  * In India, cancer cervix accounts for 23.5% of all cancers in women.
  * **Serotypes 6 and 11:** (Noted variably as 6 and 4 or 6 and 9 in some literature texts) are associated with 90% of genital warts and their transmission to women.

### Types of HPV Vaccines
Two primary types of vaccines are currently licensed and utilized to confer active immunity against Human papillomavirus:

| Feature | Bivalent Vaccine (HPV2) | Quadrivalent Vaccine (HPV4) |
| :--- | :--- | :--- |
| **Brand Name** | Cervarix | Gardasil |
| **Serotypes Covered** | 16, 18 | 16, 18, 6, and 9* |
| **Protection Profile** | Cervical cancer | Cervical cancer, Genital warts, anogenital cancers |
| **Schedule for >15 years**| 0, 1, and 2 months | 0, 2, and 6 months |

*\*Note: The cited source material specifically lists serotypes 16, 18, 6, and 9 for the quadrivalent formulation.*

### Indications and Target Population
* The vaccine is primarily targeted at adolescent girls and is broadly recommended for adolescents and women up to 35 years of age.
* The Quadrivalent vaccine (HPV4), administered as a 3-dose series, is also licensed for use in males in select countries.

### Immunization Schedule
The vaccination schedule is heavily dependent on the age of initiation and the immune status of the individual.

* **Age 9 to 14 years:**
  * Administered as a **2-dose series** given 6 months apart.
* **Age 15 years and older (or Immunocompromised patients):**
  * Administered as a **3-dose series**.
  * For HPV2 (Cervarix), doses are given at 0, 1, and 2 months.
  * For HPV4 (Gardasil), doses are given at 0, 2, and 6 months.
* Historically, routine immunization guidelines have also recommended a course of 3 injections for girls aged 12–13 years.

### Efficacy and Storage
* **Efficacy:** The vaccine demonstrates an efficacy of >90% against cervical cancer.
* **Storage:** The vaccine must be maintained in the cold chain at temperatures between **2–8°C**.

### Adverse Effects Following Immunization
* **Local Reactions:** Local pain and swelling are the most frequently reported adverse events, occurring in approximately 84% of recipients.
* **Systemic Reactions:** [[Fever]] occurs in about 10% of individuals receiving the vaccine.

### Socio-demographic Disparities and Barriers
* Significant disparities exist in HPV vaccine coverage among different demographic groups.
* Certain minority adolescent females, such as black and Hispanic girls, have lower vaccination rates compared to white females.
* **Common Barriers:** Major reasons for non-vaccination include parental concerns about vaccine safety and the lack of a provider recommendation.
* Conversely, black and Hispanic male adolescents have been shown to have higher rates of HPV vaccine coverage compared to white males.

> [!warning] Diagram Alert
> Flowchart depicting the age-based algorithm for determining a 2-dose versus 3-dose HPV vaccination schedule

### Mnemonic
**"HPV"**
* **H** - **H**igh efficacy (>90%) against **H**igh-risk strains (16, 18)
* **P** - **P**re-exposure is best (Target 9-14 years for 2 doses)
* **V** - **V**ery safe (Mainly local pain/swelling), prevents **V**aginal/Cervical cancers & Warts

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
