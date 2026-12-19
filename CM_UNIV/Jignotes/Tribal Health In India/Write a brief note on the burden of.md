---
status: pending
tags: []
subject: Community medicine
topic: Tribal Health In India
up: 433
---

# Write a brief note on the burden of

# Burden of Disease in the Tribal Community in India

The tribal population in India is undergoing a rapid epidemiological transition, resulting in a unique and challenging <u>**Triple Burden of Disease**</u>. This encompasses malnutrition and communicable diseases, an emerging wave of non-communicable diseases (NCDs), and mental health issues including high rates of addiction.

### 1. Communicable Diseases
The tribal community bears a highly disproportionate burden of infectious diseases due to poor sanitation, unhygienic living conditions, and geographical isolation.
*   **Tuberculosis (TB):** The estimated prevalence of pulmonary TB in the tribal community is staggeringly high at **703 per 100,000 population**, compared to the national average of 256 per 100,000.
*   **Malaria & Vector-Borne Diseases:** Despite constituting only ~8.6% of the national population, tribal communities account for:
    *   **30%** of all malaria cases.
    *   Over **60%** of *Plasmodium falciparum* cases.
    *   **50%** of the total malaria-associated mortality in India.
*   **Leprosy:** The community sees a high case detection rate, with Scheduled Tribes (ST) contributing to nearly **18.9% of all new leprosy cases** detected annually.
*   **Others:** High prevalence of diarrheal diseases, Hepatitis, sexually transmitted diseases, and parasitic infestations.

### 2. Non-Communicable Diseases (NCDs)
Rapid urbanization, changing lifestyles, and environmental distress have led to a sharp rise in NCDs.
*   **Hypertension:** **One out of every four** tribal adults suffers from hypertension. Astonishingly, *two out of three* affected individuals do not even know the signs and symptoms, and only 5% of men and 9% of women are aware of their hypertensive status.
*   **Blindness and Visual Impairment:** Avoidable blindness remains a significant challenge due to a lack of screening and specialty care access.

### 3. Genetic Disorders
Due to high rates of endogamy and geographical isolation, certain genetic disorders are extremely prevalent:
*   **Sickle Cell Anemia and Thalassemia:** The prevalence of the sickle cell trait varies between **1% to 40%** in different tribal communities. The more severe form (sickle cell anemia) is seen in **1 in 86 births** in central India.
*   **G6PD Deficiency:** The prevalence ranges from **0.7% to 15.6%** in various primitive tribal populations.

### 4. Mental Health and Addictions
*   **Tobacco:** A massive **72% of tribal men** (aged 15-54 years) use tobacco, compared to 56% of non-tribal men.
*   **Alcohol:** Nearly **50% of tribal men** consume some form of alcohol. 

### 5. Animal Attacks & Violence
Given their proximity to forests, tribal populations frequently suffer from morbidity and mortality due to animal bites (snakes, scorpions, and dogs).

---

### **Comparative Disease Burden: Tribal vs. National Average**

| Disease / Health Indicator | Tribal Population Burden | General/National Average |
| :--- | :--- | :--- |
| **Pulmonary Tuberculosis** | 703 per 100,000 population | 256 per 100,000 population |
| **Malaria (*P. falciparum*)** | > 60% of national cases | < 40% of national cases |
| **Malaria Mortality** | ~ 50% of national deaths | Remaining 50% |
| **Tobacco Use (Males)** | 72% | 56% |
| **Sickle Cell Trait** | 1% to 40% (highly variable) | Extremely low overall |

---

### **Mnemonic to remember Tribal Disease Burden**
Think of the phrase: **"TRIBAL MATCH"**

*   **T** - **T**uberculosis (Extremely high prevalence)
*   **R** - **R**espiratory & Skin infections
*   **I** - **I**gnorance of NCDs (High undetected Hypertension)
*   **B** - **B**lindness & Visual Impairment
*   **A** - **A**nimal attacks (Snakes, Scorpions)
*   **L** - **L**eprosy (Disproportionate caseload)
*   **M** - **M**alaria (Accounts for 50% of deaths)
*   **A** - **A**ddiction (Tobacco & Alcohol)
*   **T** - **T**hallesemia
*   **C** - **C**ommunicable Diseases (Triple burden)
*   **H** - **H**emoglobinopathies (Sickle cell anemia & G6PD)

---

### **Clinical Relevance & Public Health Action**
Because the tribal population suffers heavily from *P. falciparum* malaria, indiscriminate use of antimalarials must be managed carefully. Also, the high prevalence of **G6PD deficiency** directly impacts treatment protocols (e.g., using Primaquine for malaria can trigger severe hemolytic anemia in these patients). Public health initiatives now aggressively focus on Mobile TB Diagnostic Vans (MTDVs), active case finding, and integrating local tribal individuals as ASHAs to bridge the deep cultural and geographical gaps in care delivery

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
