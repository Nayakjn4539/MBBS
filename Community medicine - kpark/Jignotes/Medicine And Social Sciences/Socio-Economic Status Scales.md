---
status: pending
tags: []
subject: Community medicine - kpark
topic: Medicine And Social Sciences
up: 140.02
Date: 2026-05-13
Time: 01:43
video link:
---
# **Socio-Economic Status (SES) Scales**

Socio-economic status is defined as the position that an individual or family occupies with reference to the prevailing average standards of cultural and material possessions, income, and participation in community activities. Since the variables affecting socio-economic status differ significantly between urban and rural settings (e.g., the influence of caste or land ownership is stronger in rural areas), separate scales have been developed for different communities.

### **Classification of SES Scales**

**1. Urban SES Scales:**

- Modified Kuppuswamy Scale
- Kulshreshtha Scale
- Srivastava Scale
- Jalota Scale

**2. Rural SES Scales:**

- Udai Pareek Scale
- Modified B.G. Prasad Scale (Applicable to _both_ Urban and Rural families)
- Radhukar Scale
- Shirpurkar Scale

**3. Student's Scale:**

- Bhardwaj Scale

**4. Non-Indian SES Scales:**

- Hollingshead (Occupation-based) Scale
- Henderson Scale
---

### **1. Modified Kuppuswamy Scale**

The Modified Kuppuswamy Scale is the most widely utilized scale for measuring the socio-economic status of **urban families**.

- **Parameters Used:** It evaluates SES based on _three_ main variables:
    1. Education of the head of the family
    2. Occupation of the head of the family
    3. Total monthly income of the family

> **Mnemonic:** _**E**_very _**O**_ne's _**I**_ncome
> 
> - _**E**_ducation (Head of family)
> - _**O**_ccupation (Head of family)
> - _**I**_ncome (Total monthly family income)

- **Scoring & Socio-economic Class:** Each parameter is given a weighted score, and the combined total score categorizes the family into one of five classes:

|Total Score|Socio-economic Class|
|:--|:--|
|**26 – 29**|Class I (Upper)|
|**16 – 25**|Class II (Upper-Middle)|
|**11 – 15**|Class III (Lower-Middle)|
|**5 – 10**|Class IV (Upper-Lower)|
|**< 5**|Class V (Lower)|

- _Note on Updating:_ While education and occupation remain relatively stable, the steady inflation and devaluation of currency demand periodic revision of the income variable based on the All India Consumer Price Index (CPI) for industrial workers.

---

### **2. Udai Pareek Scale**

The Udai Pareek Scale attempts to comprehensively measure the socio-economic status of a **rural family**.

- **Key Feature:** This scale is unique and highly effective in agrarian setups because it is **not dependent on income**.
- **Parameters Used:** It is based on _nine_ distinct items:

> **Mnemonic:** _**C**_lever _**O**_wls _**L**_ike _**E**_ating _**S**_ome _**H**_uge _**F**_at _**M**_ice & _**F**_rogs
> 
> - _**C**_aste
> - _**O**_ccupation (Head of family)
> - _**L**_and holding
> - _**E**_ducation (Head of family)
> - _**S**_ocial participation (Level of participation of the head of family)
> - _**H**_ousing
> - _**F**_arm power (e.g., drought animals like bullocks, or mechanical power like tractors)
> - _**M**_aterial possessions
> - _**F**_amily (Type, size, and distinctive features)

- **Scoring & Socio-economic Class:**

|Total Score|Socio-economic Class|
|:--|:--|
|**> 43**|Class I (Upper)|
|**33 – 42**|Class II (Upper-Middle)|
|**24 – 32**|Class III (Lower-Middle)|
|**13 – 23**|Class IV (Upper-Lower)|
|**< 13**|Class V (Lower)|

---

### **3. Modified B.G. Prasad Scale**

- **Applicability:** This is the _only_ universally applicable scale from which the socio-economic status of **both urban and rural families** can be determined.
- **Parameter Used:** It is entirely based on a single variable: **Per capita monthly income**.
- **Scoring & Updating:** Because it relies exclusively on income, the threshold values for Class I through V must be constantly updated using the latest Consumer Price Index (CPI) to reflect current economic realities.

---

### **Clinical & Public Health Relevance**

Socio-economic status is arguably the most pervasive determinant of health and disease distribution in any population:

- **Lower Socio-economic Classes:** Poverty is the single biggest cause of death, disease, and suffering. Lower SES is directly associated with higher Infant Mortality Rates (IMR), higher Maternal Mortality Rates (MMR), decreased life expectancy, and a significantly higher burden of communicable diseases (like tuberculosis and gastrointestinal infections) due to overcrowding, poor sanitation, and malnutrition. Additionally, social ill-health (e.g., drug abuse, delinquency) is more frequent.
- **Upper Socio-economic Classes:** While affluence is linked to a longer life expectancy and better nutritional status, it brings its own set of challenges. Upper SES groups show a much higher incidence of non-communicable, lifestyle-related conditions such as coronary heart disease, hypertension, obesity, and diabetes due to sedentary lifestyles and over-nutrition.

Determining a patient's SES using these scales helps the clinician evaluate the patient's holistic risk profile, understand their ability to afford and comply with treatment, and tailor interventions that span both medical care and social remedies.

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
